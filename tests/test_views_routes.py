"""HTTP tests for saved-view routes (CRUD, validation, and 404s)."""


def _seed_server(client, login):
    login()
    assert (
        client.post("/entities", data={"name": "Server"}, follow_redirects=False).status_code == 303
    )
    assert (
        client.post(
            "/entities/1/attributes",
            data={"name": "Name", "data_type": "text", "is_required": "on"},
            follow_redirects=False,
        ).status_code
        == 303
    )
    assert (
        client.post(
            "/entities/1/attributes",
            data={"name": "Cores", "data_type": "integer"},
            follow_redirects=False,
        ).status_code
        == 303
    )
    assert (
        client.post(
            "/entities/1/attributes",
            data={"name": "Status", "data_type": "enum", "options": "active\nretired"},
            follow_redirects=False,
        ).status_code
        == 303
    )
    for name, cores in [("alpha", "4"), ("bravo", "8")]:
        assert (
            client.post(
                "/entities/1/records",
                data={"name": name, "cores": cores, "status": "active"},
                follow_redirects=False,
            ).status_code
            == 303
        )


def test_views_index_renders(client, login):
    _seed_server(client, login)
    assert client.get("/views").status_code == 200


def test_new_view_choose_entity(client, login):
    _seed_server(client, login)
    assert client.get("/views/new").status_code == 200


def test_new_view_with_entity(client, login):
    _seed_server(client, login)
    assert client.get("/views/new", params={"entity_id": 1}).status_code == 200


def test_new_view_missing_entity_404(client, login):
    _seed_server(client, login)
    assert client.get("/views/new", params={"entity_id": 9999}).status_code == 404


def test_create_view(client, login):
    _seed_server(client, login)
    resp = client.post(
        "/views",
        data={
            "name": "Active Servers",
            "entity_id": "1",
            "columns": ["name", "cores"],
            "sort_slug": "cores",
            "sort_dir": "desc",
            "filter_slug": ["status"],
            "filter_op": ["eq"],
            "filter_value": ["active"],
        },
        follow_redirects=False,
    )
    assert resp.status_code == 303
    assert "/views/1" in resp.headers["location"]
    # Legacy plain-slug sort is preserved.
    assert '"slug": "cores"' in client.get("/views/1/edit").text


def test_create_view_sort_by_base_column_encoding(client, login):
    _seed_server(client, login)
    resp = client.post(
        "/views",
        data={
            "name": "V",
            "entity_id": "1",
            "col": ["base:name"],
            "sort_col": "base:name",
            "sort_dir": "desc",
        },
        follow_redirects=False,
    )
    assert resp.status_code == 303
    assert '"slug": "name"' in client.get("/views/1/edit").text


def test_create_view_sort_by_related_column(client, login):
    _seed_with_references(client, login)
    resp = client.post(
        "/views",
        data={
            "name": "V",
            "entity_id": "3",
            "col": ["rel:up:rack:2:first→name"],
            "sort_col": "rel:up:rack:2:first→name",
            "sort_dir": "desc",
        },
        follow_redirects=False,
    )
    assert resp.status_code == 303
    html = client.get("/views/1/edit").text
    assert '"col"' in html
    assert '"attr": "name"' in html
    # The sorted view renders fine.
    assert client.get("/views/1").status_code == 200


def test_view_form_sort_select_is_column_driven(client, login):
    _seed_server(client, login)
    html = client.get("/views/new", params={"entity_id": 1}).text
    assert 'name="sort_col"' in html
    assert 'name="sort_slug"' not in html


def test_view_export_csv(client, login):
    _seed_with_references(client, login)
    client.post(
        "/views",
        data={
            "name": "V",
            "entity_id": "3",
            "col": ["base:name", "rel:up:rack:2:first→name"],
        },
        follow_redirects=False,
    )
    resp = client.get("/views/1/export")
    assert resp.status_code == 200
    assert resp.headers["content-type"].startswith("text/csv")
    assert 'attachment; filename="v.csv"' in resp.headers["content-disposition"]
    body = resp.text.lstrip("\ufeff")
    assert body.startswith("Name,Rack › Name")
    assert "R1" in body


def test_view_export_404(client, login):
    login()
    assert client.get("/views/9999/export").status_code == 404


def test_create_view_requires_name(client, login):
    _seed_server(client, login)
    resp = client.post("/views", data={"name": "", "entity_id": "1"}, follow_redirects=False)
    assert resp.status_code == 400


def test_create_view_missing_entity_404(client, login):
    _seed_server(client, login)
    resp = client.post("/views", data={"name": "X", "entity_id": "9999"}, follow_redirects=False)
    assert resp.status_code == 404


def test_view_detail(client, login):
    _seed_server(client, login)
    client.post("/views", data={"name": "V", "entity_id": "1"}, follow_redirects=False)
    assert client.get("/views/1").status_code == 200


def test_view_detail_404(client, login):
    _seed_server(client, login)
    assert client.get("/views/9999").status_code == 404


def test_edit_view_page(client, login):
    _seed_server(client, login)
    client.post("/views", data={"name": "V", "entity_id": "1"}, follow_redirects=False)
    assert client.get("/views/1/edit").status_code == 200


def test_edit_view_page_404(client, login):
    _seed_server(client, login)
    assert client.get("/views/9999/edit").status_code == 404


def test_update_view(client, login):
    _seed_server(client, login)
    client.post("/views", data={"name": "V", "entity_id": "1"}, follow_redirects=False)
    resp = client.post(
        "/views/1/edit", data={"name": "Renamed", "entity_id": "1"}, follow_redirects=False
    )
    assert resp.status_code == 303
    assert "Renamed" in client.get("/views/1").text


def test_update_view_requires_name(client, login):
    _seed_server(client, login)
    client.post("/views", data={"name": "V", "entity_id": "1"}, follow_redirects=False)
    resp = client.post("/views/1/edit", data={"name": "", "entity_id": "1"}, follow_redirects=False)
    assert resp.status_code == 400


def test_view_column_reorder_persists(client, login):
    """Column order on the edit form is submitted via DOM order."""
    _seed_server(client, login)
    # Create with name → cores → status.
    resp = client.post(
        "/views",
        data={
            "name": "Ordered View",
            "entity_id": "1",
            "col": ["base:name", "base:cores", "base:status"],
            "sort_col": "",
            "sort_dir": "asc",
        },
        follow_redirects=False,
    )
    assert resp.status_code == 303
    # Location format: /views/{id}?flash=...; strip query to get the id.
    loc = resp.headers["location"].split("?")[0].strip("/")
    parts = loc.split("/")
    assert len(parts) >= 2 and parts[-2] == "views"
    view_id = int(parts[-1])

    # Edit and reorder to status → cores → name.
    resp = client.post(
        f"/views/{view_id}/edit",
        data={
            "name": "Ordered View (renamed)",
            "col": ["base:status", "base:cores", "base:name"],
            "sort_col": "",
            "sort_dir": "asc",
        },
        follow_redirects=False,
    )
    assert resp.status_code == 303

    # Verify order persisted: in the detail page's column headers, "Name" appears after "Cores".
    page = client.get(f"/views/{view_id}")
    assert "Name" in page.text.split("Cores")[1]  # reordering worked


def test_edit_form_has_column_reorder_handle_and_buttons(client, login):
    """The edit form shows drag handle and ▲▼ buttons; sort select is driven by columns."""
    _seed_server(client, login)
    # Create one view so /views/{id}/edit exists.
    client.post(
        "/views",
        data={"name": "Test View", "entity_id": "1", "columns": ["name"]},
        follow_redirects=False,
    )
    client.post(
        "/entities/1/attributes",
        data={"name": "Extra", "data_type": "text"},
        follow_redirects=False,
    )
    page = client.get("/views/1/edit")
    assert page.status_code == 200
    # Check that the column-row template includes the drag handle and move buttons.
    # The template is used via cloning; we look for the static markup fragments.
    assert "drag-handle" in page.text
    assert "col-move" in page.text or "row-move" in page.text


def test_delete_view(client, login):
    _seed_server(client, login)
    client.post("views", data={"name": "ToDelete", "entity_id": "1"}, follow_redirects=False)
    assert client.post("/views/1/delete", follow_redirects=False).status_code == 303
    assert client.get("/views/1").status_code == 404


def test_delete_view_404(client, login):
    _seed_server(client, login)
    assert client.post("/views/9999/delete", follow_redirects=False).status_code == 404


def _seed_with_references(client, login):
    """Site (1) <- Rack (2) <- Server (3); one record chain S1 <- R1 <- A."""
    login()
    for name in ["Site", "Rack", "Server"]:
        assert (
            client.post("/entities", data={"name": name}, follow_redirects=False).status_code == 303
        )
    assert (
        client.post(
            "/entities/1/attributes",
            data={"name": "Name", "data_type": "text"},
            follow_redirects=False,
        ).status_code
        == 303
    )
    assert (
        client.post(
            "/entities/2/attributes",
            data={"name": "Name", "data_type": "text"},
            follow_redirects=False,
        ).status_code
        == 303
    )
    assert (
        client.post(
            "/entities/2/attributes",
            data={
                "name": "Site",
                "data_type": "reference",
                "reference_entity_id": "1",
                "cardinality": "one",
            },
            follow_redirects=False,
        ).status_code
        == 303
    )
    assert (
        client.post(
            "/entities/3/attributes",
            data={"name": "Name", "data_type": "text"},
            follow_redirects=False,
        ).status_code
        == 303
    )
    assert (
        client.post(
            "/entities/3/attributes",
            data={
                "name": "Rack",
                "data_type": "reference",
                "reference_entity_id": "2",
                "cardinality": "one",
            },
            follow_redirects=False,
        ).status_code
        == 303
    )
    # Records: site #1, rack #2 (site=1), server #3 (rack=2).
    assert (
        client.post("/entities/1/records", data={"name": "S1"}, follow_redirects=False).status_code
        == 303
    )
    assert (
        client.post(
            "/entities/2/records", data={"name": "R1", "site": "1"}, follow_redirects=False
        ).status_code
        == 303
    )
    assert (
        client.post(
            "/entities/3/records", data={"name": "A", "rack": "2"}, follow_redirects=False
        ).status_code
        == 303
    )


def test_create_view_with_related_columns(client, login):
    _seed_with_references(client, login)
    resp = client.post(
        "/views",
        data={
            "name": "Servers",
            "entity_id": "3",
            "col": ["base:name", "rel:up:rack:2:first→name"],
        },
        follow_redirects=False,
    )
    assert resp.status_code == 303
    html = client.get("/views/1").text
    assert "Rack › Name" in html
    assert "<th>Name</th>" in html
    assert "R1" in html


def test_create_view_malformed_column_values_ignored(client, login):
    _seed_with_references(client, login)
    resp = client.post(
        "/views",
        data={"name": "V", "entity_id": "3", "col": ["garbage", "rel:up:nope:2:first→name"]},
        follow_redirects=False,
    )
    assert resp.status_code == 303
    # No valid columns -> every attribute is shown.
    assert "<th>Name</th>" in client.get("/views/1").text
    assert "<th>Rack</th>" in client.get("/views/1").text


def test_edit_view_page_embeds_graph_and_replays_columns(client, login):
    _seed_with_references(client, login)
    client.post(
        "/views",
        data={"name": "V", "entity_id": "3", "col": ["rel:up:rack:2:first→name"]},
        follow_redirects=False,
    )
    html = client.get("/views/1/edit").text
    assert '"base"' in html
    assert '"entities"' in html
    # Stored column config is embedded for the JS replay.
    assert '"ref": "rack"' in html
    assert '"many": "first"' in html


def test_view_form_has_icon_text_input(client, login):
    _seed_server(client, login)
    html = client.get("/views/new", params={"entity_id": 1}).text
    assert 'name="icon"' in html
    assert 'type="text" name="icon"' in html


def test_create_view_with_icon_shows_in_sidebar(client, login):
    _seed_server(client, login)
    resp = client.post(
        "/views", data={"name": "V", "entity_id": "1", "icon": "fa-bolt"}, follow_redirects=False
    )
    assert resp.status_code == 303
    assert "fa-bolt" in client.get("/dashboard").text


def test_update_view_icon(client, login):
    _seed_server(client, login)
    client.post(
        "/views", data={"name": "V", "entity_id": "1", "icon": "fa-bolt"}, follow_redirects=False
    )
    client.post(
        "/views/1/edit",
        data={"name": "V", "entity_id": "1", "icon": "fa-cloud"},
        follow_redirects=False,
    )
    html = client.get("/dashboard").text
    assert "fa-cloud" in html
    assert "fa-bolt" not in html


def test_view_icon_accepts_free_text(client, login):
    _seed_server(client, login)
    resp = client.post(
        "/views", data={"name": "V", "entity_id": "1", "icon": "bogus"}, follow_redirects=False
    )
    assert resp.status_code == 303
    html = client.get("/dashboard").text
    assert "fa-bogus" in html  # normalised by the icon_class filter, as with entity icons


def test_sidebar_sections_and_custom_views(client, login):
    _seed_server(client, login)
    client.post("/views", data={"name": "Servers View", "entity_id": "1"}, follow_redirects=False)
    client.post(
        "/views",
        data={"name": "Cores View", "entity_id": "1", "icon": "fa-bolt"},
        follow_redirects=False,
    )
    html = client.get("/dashboard").text
    # Level-1: Dashboard link + three section titles (Data, Views, Configuration).
    assert html.count("nav-section-title") == 3
    assert ">Data</span>" in html
    assert ">Configuration</span>" in html
    assert "fa-layer-group" in html  # Data section icon
    # Level-2: entities point at their records lists.
    assert 'href="/entities/1/records"' in html
    assert "fa-cube" in html  # fallback icon for the entity without one
    # Level-2 custom views in the sidebar, ordered by name.
    assert 'href="/views/1"' in html
    assert 'href="/views/2"' in html
    assert "Servers View" in html
    assert "fa-table" in html  # fallback icon for the view without one
    assert "fa-bolt" in html  # chosen icon
    # Configuration items: admin sees Users and Backup.
    assert 'aria-label="Users"' in html
    assert 'aria-label="Backup"' in html
    assert 'aria-label="Entities"' in html


def test_sidebar_active_state_on_records_pages(client, login):
    _seed_server(client, login)
    html = client.get("/entities/1/records").text
    # The Data child for the entity is active; the Configuration Entities
    # item is not (records pages belong to Data).
    assert 'href="/entities/1/records" class="nav-item nav-sub active"' in html
    assert 'href="/entities" class="nav-item nav-sub"' in html
    # Schema pages keep the Configuration Entities item active.
    detail = client.get("/entities/1").text
    assert 'href="/entities" class="nav-item nav-sub active"' in detail
    assert 'href="/entities/1/records" class="nav-item nav-sub"' in detail


# --------------------------------------------------------------------------- #
# Record actions (per view)
# --------------------------------------------------------------------------- #


def _create_view(client, **extra):
    data = {"name": "V", "entity_id": "1", "col": ["base:cores"], **extra}
    return client.post("/views", data=data, follow_redirects=False)


def _checkbox_is_checked(html: str, name: str) -> bool:
    index = html.index(f'name="{name}"')
    return "checked" in html[index : index + 80]


def test_view_record_actions_are_off_by_default(client, login):
    _seed_server(client, login)
    _create_view(client)
    html = client.get("/views/1").text
    assert "Add record" not in html
    assert 'class="row-actions"' not in html


def test_view_record_actions_add_button_and_row_buttons(client, login):
    _seed_server(client, login)
    _create_view(client, record_actions="on")
    html = client.get("/views/1").text
    assert "Add record" in html
    # One actions cell per row (alpha and bravo).
    assert html.count('class="row-actions"') == 2
    assert "action-btn action-btn-edit" in html
    assert "action-btn action-btn-clone" in html
    assert "action-btn action-btn-danger" in html
    assert 'action="/records/1/delete"' in html
    assert html.index("/records/1/edit") < html.index("/records/1/clone")
    assert html.index("/records/1/clone") < html.index('action="/records/1/delete"')


def test_view_record_actions_column_comes_first(client, login):
    _seed_server(client, login)
    _create_view(client, record_actions="on")
    html = client.get("/views/1").text
    table = html[html.index('<table class="table"') :]
    assert table.index('class="no-sort"') < table.index('<th class="num">Cores</th>')


def test_new_view_form_defaults_record_actions_to_on(client, login):
    _seed_server(client, login)
    html = client.get("/views/new", params={"entity_id": 1}).text
    assert _checkbox_is_checked(html, "record_actions")


def test_edit_view_form_defaults_record_actions_to_off(client, login):
    _seed_server(client, login)
    _create_view(client)
    html = client.get("/views/1/edit").text
    assert not _checkbox_is_checked(html, "record_actions")


def test_view_form_offers_record_actions_before_advanced_filters(client, login):
    _seed_server(client, login)
    html = client.get("/views/new", params={"entity_id": 1}).text
    assert html.index("record_actions") < html.index("advanced_filter")


def test_record_actions_can_be_switched_off_again(client, login):
    _seed_server(client, login)
    _create_view(client, record_actions="on")
    client.post(
        "/views/1/edit",
        data={"name": "V", "entity_id": "1", "col": ["base:cores"]},
        follow_redirects=False,
    )
    html = client.get("/views/1").text
    assert "Add record" not in html
    assert 'class="row-actions"' not in html


# --------------------------------------------------------------------------- #
# Grand totals
# --------------------------------------------------------------------------- #


def test_view_totals_render_in_the_footer(client, login):
    _seed_server(client, login)
    _create_view(client, col_total=["sum"])
    html = client.get("/views/1").text
    assert "<tfoot>" in html
    assert 'class="total-cell num" title="sum"' in html and "<strong>12</strong>" in html


def test_view_totals_follow_the_filters(client, login):
    _seed_server(client, login)
    _create_view(
        client,
        col_total=["sum"],
        filter_slug=["name"],
        filter_op=["eq"],
        filter_value=["alpha"],
    )
    html = client.get("/views/1").text
    assert 'class="total-cell num" title="sum"' in html and "<strong>4</strong>" in html


def test_view_totals_are_skipped_for_text_columns(client, login):
    _seed_server(client, login)
    _create_view(client, col=["base:name"], col_total=["sum"])
    html = client.get("/views/1").text
    assert "<tfoot>" not in html


def test_view_without_totals_has_no_footer(client, login):
    _seed_server(client, login)
    _create_view(client)
    assert "<tfoot>" not in client.get("/views/1").text


def test_view_edit_form_replays_the_stored_total(client, login):
    _seed_server(client, login)
    _create_view(client, col_total=["avg"])
    html = client.get("/views/1/edit").text
    assert '"totals": {"cores": "avg"}' in html


def test_view_totals_survive_an_advanced_filter_rerender(client, login):
    _seed_server(client, login)
    _create_view(client, col_total=["sum"], advanced_filter="on")
    html = client.post(
        "/views/1/filters",
        data={"action": "add", "col": "quick", "value": "alpha"},
        headers={"HX-Request": "true"},
    ).text
    assert 'class="total-cell num" title="sum"' in html and "<strong>4</strong>" in html


def test_totals_need_a_matching_column_row(client, login):
    """A `col_total` without a paired `col` (or with a dud op) is ignored."""
    _seed_server(client, login)
    _create_view(client, col=[], col_total=["sum"])
    assert "<tfoot>" not in client.get("/views/1").text


def test_view_action_links_carry_the_return_target(client, login):
    """Add/edit/delete started on a view page come back to that view."""
    _seed_server(client, login)
    _create_view(client, record_actions="on")
    html = client.get("/views/1").text
    assert "/entities/1/records/new?next=/views/1" in html
    assert "/records/1/edit?next=/views/1" in html
    assert "/records/1/clone?next=/views/1" in html
    assert '<input type="hidden" name="next" value="/views/1">' in html
