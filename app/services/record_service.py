"""Business logic for records: dynamic validation, CRUD, and display."""

from __future__ import annotations

import re
from decimal import Decimal, InvalidOperation
from typing import Any

from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.models.attribute import Attribute
from app.models.entity import Entity
from app.models.enums import DataType
from app.models.mixins import utcnow
from app.models.record import Record
from app.models.user import User
from app.services.validation import ValidationError, coerce_value


class RecordError(ValueError):
    """Raised for invalid record data.

    ``field_errors`` maps attribute slug -> message for per-field display;
    messages without an attribute (e.g. the entity key) appear under ``None``.
    """

    def __init__(self, message: str, field_errors: dict[str | None, str] | None = None):
        super().__init__(message)
        self.field_errors = field_errors or {}


def active_attributes(attributes: list[Attribute]) -> list[Attribute]:
    """Return the attributes shown on (and validated for) record forms."""
    return [a for a in attributes if a.is_active]


def username_map(db: Session) -> dict[int, str]:
    """Map user id -> username for attribution display."""
    return {u.id: u.username for u in db.execute(select(User)).scalars()}


# --------------------------------------------------------------------------- #
# CRUD
# --------------------------------------------------------------------------- #


def list_records(db: Session, entity_id: int) -> list[Record]:
    return list(
        db.execute(
            select(Record)
            .where(Record.entity_id == entity_id, Record.deleted_at.is_(None))
            .order_by(Record.id.desc())
        ).scalars()
    )


def count_records(db: Session, entity_id: int) -> int:
    """SQL-side record count (avoids materialising the whole entity)."""
    return (
        db.scalar(
            select(func.count(Record.id)).where(
                Record.entity_id == entity_id, Record.deleted_at.is_(None)
            )
        )
        or 0
    )


def get_record(db: Session, record_id: int) -> Record | None:
    return db.get(Record, record_id)


def create_record(
    db: Session,
    entity: Entity,
    attributes: list[Attribute],
    raw: dict[str, Any],
    user_id: int | None = None,
) -> Record:
    data, errors = validate_record_data(db, active_attributes(attributes), raw)
    if errors:
        raise RecordError("; ".join(msg for _, msg in errors), _field_errors(errors))
    record = Record(entity_id=entity.id, data=data, created_by=user_id, updated_by=user_id)
    db.add(record)
    db.commit()
    return record


def update_record(
    db: Session,
    record: Record,
    attributes: list[Attribute],
    raw: dict[str, Any],
    user_id: int | None = None,
) -> Record:
    """Apply a submitted record form (``raw`` holds every active attribute).

    An unchecked checkbox is absent from the form, so absence does not mean
    "keep the current value" here — callers doing partial updates (the MCP
    tool, CSV import) merge the current values into ``raw`` first.
    """
    data, errors = validate_record_data(
        db, active_attributes(attributes), raw, exclude_record_id=record.id
    )
    if errors:
        raise RecordError("; ".join(msg for _, msg in errors), _field_errors(errors))
    # Preserve values for inactive attributes (not submitted from the form).
    inactive_slugs = {a.slug for a in attributes if not a.is_active}
    merged = {slug: record.data[slug] for slug in inactive_slugs if slug in record.data}
    merged.update(data)
    record.data = merged
    record.updated_by = user_id
    db.commit()
    return record


def soft_delete_record(db: Session, record: Record) -> None:
    record.deleted_at = utcnow()
    db.commit()


def _field_errors(errors: list[tuple[str | None, str]]) -> dict[str | None, str]:
    """Collapse (slug, message) pairs into a slug -> first-message dict."""
    result: dict[str | None, str] = {}
    for slug, msg in errors:
        result.setdefault(slug, msg)
    return result


# --------------------------------------------------------------------------- #
# Validation
# --------------------------------------------------------------------------- #


def validate_record_data(
    db: Session,
    attributes: list[Attribute],
    raw: dict[str, Any],
    exclude_record_id: int | None = None,
    enforce_key: bool = True,
    existing_records: list[Record] | None = None,
    unique_index: dict[tuple[Any, Any], int] | None = None,
    key_index: dict[tuple[Any, ...], int] | None = None,
) -> tuple[dict[str, Any], list[tuple[str | None, str]]]:
    """Validate raw form data against ``attributes``.

    Returns ``(canonical_data, errors)`` where ``canonical_data`` maps attribute
    slug -> canonical value and each error is ``(slug | None, message)``
    (``None`` marks errors without a field, like the entity key).
    ``exclude_record_id`` skips one record in the uniqueness check (the record
    being edited). ``existing_records`` is an optional preloaded record list
    (CSV import reuses it across rows instead of re-querying per row).

    ``unique_index`` and ``key_index`` are prebuilt O(1) lookup maps used by
    bulk importers (CSV) so the duplicate/key checks stay constant-time per
    row instead of scanning the whole record list: ``unique_index`` maps
    ``(attribute slug, normalised value) -> record id`` (see
    :func:`unique_value_key`), ``key_index`` maps the canonical entity-key
    tuple -> record id. When either is ``None`` the corresponding check falls
    back to the linear scan over ``existing_records``.
    """
    unique_attrs = [a for a in attributes if a.is_unique]
    key_attrs = [a for a in attributes if a.is_key]
    if existing_records is None:
        if unique_attrs or key_attrs:
            existing_records = list(
                db.execute(
                    select(Record).where(
                        Record.entity_id == attributes[0].entity_id,
                        Record.deleted_at.is_(None),
                    )
                ).scalars()
            )
        else:
            existing_records = []

    data: dict[str, Any] = {}
    errors: list[tuple[str | None, str]] = []
    for attr in attributes:
        raw_value = raw.get(attr.slug)
        try:
            value = coerce_attribute_value(attr, raw_value)
        except (ValidationError, ValueError) as exc:
            errors.append((attr.slug, f"{attr.name}: {exc}"))
            continue

        if value is None or value == []:
            if attr.is_required:
                errors.append((attr.slug, f"{attr.name} is required."))
                continue
            if attr.default_value is not None:
                # Reference defaults are stored raw in the schema (ids entered
                # as strings); coerce them so records get canonical values.
                if attr.data_type_enum == DataType.REFERENCE:
                    default = attr.default_value
                    # Many-ref defaults come from the schema form as "1|3|5"
                    # strings; split them so records store list[int].
                    if (
                        attr.cardinality == "many"
                        and isinstance(default, str)
                        and not isinstance(default, list)
                    ):
                        default = [t.strip() for t in re.split(r"[|;]", default) if t.strip()]
                    try:
                        data[attr.slug] = _coerce_reference(attr, default)
                    except (ValidationError, ValueError):
                        data[attr.slug] = attr.default_value
                else:
                    data[attr.slug] = attr.default_value
            continue

        if attr.is_unique:
            duplicate = False
            if unique_index is not None and not isinstance(value, list):
                index_key = unique_value_key(attr, value)
                if index_key is not None:
                    other_id = unique_index.get((attr.slug, index_key))
                    duplicate = other_id is not None and other_id != exclude_record_id
            else:
                duplicate = _duplicate_value(existing_records, attr, value, exclude_record_id)
            if duplicate:
                errors.append((attr.slug, f"{attr.name} must be unique."))
                continue

        data[attr.slug] = value

    # Entity key: the combination of key-attribute values identifies a record
    # and must be unique — including partial keys. Missing values compare as
    # None: None == None (collides), None != any value (the string "empty"
    # is a regular value, not an empty one). Callers that already resolved
    # the key themselves (e.g. CSV import upserts) may skip the check.
    if enforce_key and key_attrs and not errors:
        key_values = _canonical_key_tuple(data, key_attrs)
        if key_index is not None:
            other_id = key_index.get(key_values)
            if other_id is not None and other_id != exclude_record_id:
                errors.append((None, "The entity key values must be unique."))
        else:
            for other in existing_records:
                if exclude_record_id is not None and other.id == exclude_record_id:
                    continue
                if _canonical_key_tuple(other.data, key_attrs) == key_values:
                    errors.append((None, "The entity key values must be unique."))
                    break
    return data, errors


def _values_equal(attr: Attribute, left: Any, right: Any) -> bool:
    """Typed equality for duplicate detection (legacy data may be untyped)."""
    if isinstance(left, list) or isinstance(right, list):
        # Many-reference values are lists; uniqueness over sets of ids is
        # meaningless — skip (cannot be a duplicate).
        return False
    if attr.data_type_enum == DataType.DECIMAL:
        try:
            return Decimal(str(left)) == Decimal(str(right))
        except InvalidOperation:
            return False
    return left == right


attribute_values_equal = _values_equal  # public alias for MCP filters


def unique_value_key(attr: Attribute, value: Any) -> Any | None:
    """Hashable normalised form of a value for the duplicate-check index.

    Must agree with :func:`_values_equal` (Decimal strings compare by value);
    ``None`` marks values that cannot participate (many-reference lists).
    """
    if isinstance(value, list):
        return None
    if attr.data_type_enum == DataType.DECIMAL:
        try:
            return Decimal(str(value))
        except InvalidOperation:
            return None
    return value


def _duplicate_value(
    existing: list[Record],
    attr: Attribute,
    value: Any,
    exclude_record_id: int | None,
) -> bool:
    """True when another (non-excluded) record already holds this attribute value."""
    for other in existing:
        if exclude_record_id is not None and other.id == exclude_record_id:
            continue
        if _values_equal(attr, other.data.get(attr.slug), value):
            return True
    return False


def _canonical_key_tuple(data: dict[str, Any], key_attrs: list[Attribute]) -> tuple[Any, ...]:
    """Key values normalised for comparison (legacy floats vs decimal strings)."""
    values: list[Any] = []
    for attr in key_attrs:
        value = data.get(attr.slug)
        if attr.data_type_enum == DataType.DECIMAL and isinstance(value, (float, str)):
            try:
                value = Decimal(str(value))
            except InvalidOperation:
                pass
        values.append(value)
    return tuple(values)


def canonical_key_values(record: Record, key_attrs: list[Attribute]) -> tuple[Any, ...]:
    """Normalised key tuple for an existing record (CSV upsert lookups)."""
    return _canonical_key_tuple(record.data or {}, key_attrs)


def coerce_attribute_value(attr: Attribute, raw_value: Any) -> Any:
    """Coerce a raw value into canonical form for a single attribute."""
    if attr.data_type_enum == DataType.BOOLEAN and raw_value is None:
        # An unchecked checkbox submits nothing; treat it as False so a boolean
        # attribute always resolves to True or False, never "unset".
        return False
    if attr.data_type_enum == DataType.REFERENCE:
        return _coerce_reference(attr, raw_value)
    value = coerce_value(attr.data_type_enum, raw_value)
    if attr.data_type_enum == DataType.ENUM and value is not None:
        options = attr.config.get("options", [])
        if value not in options:
            raise ValidationError(f"'{value}' is not one of the allowed options.")
    return value


def best_effort_coerce(attributes: list[Attribute], raw: dict[str, Any]) -> dict[str, Any]:
    """Coerce raw values for form re-rendering, preserving invalid input as-is."""
    current: dict[str, Any] = {}
    for attr in attributes:
        raw_value = raw.get(attr.slug)
        try:
            current[attr.slug] = coerce_attribute_value(attr, raw_value)
        except (ValidationError, ValueError):
            current[attr.slug] = raw_value
    return current


def _coerce_reference(attr: Attribute, raw_value: Any) -> Any:
    cardinality = attr.config.get("cardinality", "one")
    if cardinality == "many":
        if raw_value is None:
            return []
        items = raw_value if isinstance(raw_value, list) else [raw_value]
        result: list[int] = []
        for item in items:
            if item in (None, ""):
                continue
            try:
                result.append(int(item))
            except (TypeError, ValueError) as exc:
                raise ValidationError(f"Invalid reference id {item!r}") from exc
        return result
    if raw_value in (None, ""):
        return None
    try:
        return int(raw_value)
    except (TypeError, ValueError) as exc:
        raise ValidationError(f"Invalid reference id {raw_value!r}") from exc


# --------------------------------------------------------------------------- #
# Display
# --------------------------------------------------------------------------- #


def title_attribute(attributes: list[Attribute]) -> Attribute | None:
    """Return the first text-like attribute, used as a record's display title.

    ``link`` counts as text-like: a URL identifies a record as well as a name
    does, and converting a text attribute to link must not demote the entity's
    titles to ``#<id>``.
    """
    title_types = (
        DataType.TEXT.value,
        DataType.TEXTAREA.value,
        DataType.LINK.value,
    )
    for attr in attributes:
        if attr.data_type in title_types:
            return attr
    return None


def build_record_titles(db: Session, entity_id: int, cache: dict | None = None) -> dict[int, str]:
    """Map record_id -> display title for every non-deleted record of an entity.

    When the entity defines a key (one or more ``is_key`` attributes, in
    display order), the title is the joined key values — these identify the
    record in reference selects and cells. Otherwise the first text
    attribute is used, with ``#<id>`` as the last-resort fallback.

    ``cache`` is an optional per-request dict; results are memoised under
    ``("titles", entity_id)``.
    """
    key = ("titles", entity_id)
    if cache is not None and key in cache:
        return cache[key]

    entity = db.execute(
        select(Entity).options(selectinload(Entity.attributes)).where(Entity.id == entity_id)
    ).scalar_one_or_none()
    if entity is None:
        return {}
    key_attrs = [a for a in entity.attributes if a.is_key and a.is_active]
    title_attr = None if key_attrs else title_attribute(entity.attributes)
    titles: dict[int, str] = {}
    # Composite key parts are joined with " ^ " — keyboard-typable and
    # practically absent from attribute data, so CSV reference cells stay
    # unambiguous. "|" and ";" are reserved for many-reference separation.
    for record in list_records(db, entity_id):
        if key_attrs:
            parts = [
                format_value(record.data.get(a.slug))
                for a in key_attrs
                if record.data.get(a.slug) is not None
            ]
            titles[record.id] = " ^ ".join(parts) or f"#{record.id}"
        elif title_attr is not None and record.data.get(title_attr.slug):
            titles[record.id] = str(record.data[title_attr.slug])
        else:
            titles[record.id] = f"#{record.id}"
    if cache is not None:
        cache[key] = titles
    return titles


def format_value(value: Any) -> str:
    """Format a canonical value for display."""
    if value is None:
        return "—"
    if isinstance(value, bool):
        return "Yes" if value else "No"
    if isinstance(value, list):
        return ", ".join(str(v) for v in value)
    return str(value)


def resolve_reference_titles(
    db: Session, entity: Entity, cache: dict | None = None
) -> dict[int, dict[int, str]]:
    """Map target_entity_id -> {record_id: title} for every reference attribute."""
    titles: dict[int, dict[int, str]] = {}
    for attr in entity.attributes:
        if attr.data_type == DataType.REFERENCE.value:
            target_id = attr.config.get("reference_entity_id")
            if target_id is not None and target_id not in titles:
                titles[target_id] = build_record_titles(db, target_id, cache=cache)
    return titles


def build_rows(
    entity: Entity,
    records: list[Record],
    titles: dict[int, dict[int, str]],
) -> list[dict[str, Any]]:
    """Build display rows: one dict per record with a ``cells`` slug->string map.

    Rows also carry a ``link_hrefs`` slug->url map for ``link`` attributes
    (templates render those as target=_blank anchors instead of plain text).
    """
    rows: list[dict[str, Any]] = []
    for record in records:
        cells: dict[str, str] = {}
        link_hrefs: dict[str, str] = {}
        for attr in entity.attributes:
            cells[attr.slug] = _display_cell(attr, record.data.get(attr.slug), titles)
            if attr.data_type == DataType.LINK.value and record.data.get(attr.slug):
                link_hrefs[attr.slug] = record.data[attr.slug]
        rows.append({"record": record, "cells": cells, "link_hrefs": link_hrefs})
    return rows


def _display_cell(attr: Attribute, value: Any, titles: dict[int, dict[int, str]]) -> str:
    if attr.data_type == DataType.REFERENCE.value:
        target_id = attr.config.get("reference_entity_id")
        cardinality = attr.config.get("cardinality", "one")
        target_titles = titles.get(target_id, {})
        if value is None:
            return "—"
        if cardinality == "many":
            ids = value if isinstance(value, list) else []
            return ", ".join(target_titles.get(i, f"#{i}") for i in ids) or "—"
        if isinstance(value, list):
            # Legacy/corrupt row: a one-cardinality ref holding a list would
            # crash the dict lookup (unhashable list) — degrade to first id.
            value = value[0] if value else None
            if value is None:
                return "—"
        return target_titles.get(value, f"#{value}")
    if attr.data_type == DataType.DECIMAL.value and isinstance(value, float):
        # Legacy rows stored float(decimal) — normalise the representation.
        return format_value(str(Decimal(str(value))))
    return format_value(value)


def reference_options(db: Session, entity: Entity) -> dict[str, list[tuple[int, str]]]:
    """Return reference attribute slugs mapped to their target records as options."""
    options: dict[str, list[tuple[int, str]]] = {}
    for attr in entity.attributes:
        if attr.data_type == DataType.REFERENCE.value:
            target_id = attr.config.get("reference_entity_id")
            if target_id is not None:
                titles = build_record_titles(db, target_id)
                options[attr.slug] = sorted(titles.items(), key=lambda kv: str(kv[1]).lower())
    return options
