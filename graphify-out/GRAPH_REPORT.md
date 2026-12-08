# Graph Report - infra-mp  (2026-12-08)

## Corpus Check
- 145 files · ~98,105 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2214 nodes · 6640 edges · 99 communities (68 shown, 31 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 657 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Vendored HTMX Library
- Entity Schema Engine
- Calculated View Columns
- RBAC and Route Auth
- Saved View Row Builder
- Record Form and Routes
- Record Route HTTP Tests
- Saved View Route Tests
- Backup and Restore
- MCP Server Tooling
- Record Query and Views
- Dashboard Widgets and Routes
- API Token Service
- Schema Update and Conversion
- Client UI JavaScript
- User Management and Deletion
- Alembic Schema Migrations
- App Config and Flash
- Attribute Model and Config
- Record User View Templates
- Docker Compose Config
- Advanced View Filter Tests
- Dashboard Widget Route Tests
- Record Service CRUD Validation
- Database Engine and Models
- GHCR Container Publish Workflow
- CSRF Middleware Protection
- Review Hardening Regression Tests
- Value Coercion and Decimal
- MCP Auth and Tool Tests
- Button Color Contrast Tests
- App Factory and Healthz
- Schema Service Edge Tests
- CSV Reference and Validation
- Dashboard Sum Widget Tests
- Numeric Aggregation Helpers
- Admin Seeding and Lifespan
- CSV Import and Parsing
- September Review Hardening Tests
- GitHub Actions CI Workflow
- Architecture and Review Docs
- Settings and Cookie Config
- CSV Export Formatting
- Data Grid Layout Tests
- HTMX Modal Fragment Tests
- Pytest Session and Fixtures
- User Management HTTP Tests
- Server Session Management
- Auth Login and Password Routes
- User Model and Routes
- API Token Management Routes
- Core Layout and Dashboard Templates
- Record Title and Schemas
- Bug Report Issue Template
- Sortable Grid Markup Tests
- Argon2id Password Hashing
- Auth Dependencies and Permissions
- Auth Route HTTP Tests
- Feature Request Issue Template
- Login Rate Limiter
- Dashboard Table Widget Tests
- Typed Sort Value Keys
- RBAC Permission HTTP Tests
- Dependabot Dependency Updates
- In-Page Confirm Dialog Tests
- Attribute Type Conversion Tests
- Alembic Migration Environment
- CSV Formula Unmarking Tests
- MCP Readiness Probe
- Attribute Drag Reorder Tests
- MCP Token Capability Verification
- Project Documentation Guides
- Related View Sum Tests
- SQLite Migrations and Restore
- Composite Keys and CSV
- Dashboard and Saved Views
- Copy Button Attribute Tests
- Widget Form Layout Tests
- Release and CI Process
- Widget Color Sanitization Tests
- Sum Card Rendering Tests
- Stat Card CSS Tests
- Computed Column Sum Tests
- Non-Numeric Sum Rejection Tests
- View-Bound Widget Entity Tests
- Color Swatch Layout Tests
- Server Rack SVG Favicon
- Security Response Headers
- HTMX 4xx Swap Handling
- Open Redirect Backslash Guard
- Project Package Manifest
- Health Check Endpoints
- Login Timing Oracle Mitigation

## God Nodes (most connected - your core abstractions)
1. `DataType` - 179 edges
2. `User` - 118 edges
3. `AttributeCreate` - 105 edges
4. `EntityCreate` - 104 edges
5. `create_entity()` - 104 edges
6. `add_attribute()` - 104 edges
7. `get_entity_with_attributes()` - 85 edges
8. `list_records()` - 77 edges
9. `create_record()` - 77 edges
10. `Attribute` - 70 edges

## Surprising Connections (you probably didn't know these)
- `Reference Target and Cardinality Lock` --references--> `update_attribute()`  [EXTRACTED]
  docs/reviews/SecurityQualityReport-2026-08-23.md → app/services/schema_service.py
- `Single RBAC Enforcement Point` --references--> `require_capability()`  [EXTRACTED]
  AGENTS.md → app/auth/dependencies.py
- `Lifespan Admin Seeding` --references--> `create_app()`  [EXTRACTED]
  AGENTS.md → app/main.py
- `MCP list_dashboard_widgets w.span Crash` --references--> `DashboardWidget`  [EXTRACTED]
  docs/reviews/OpenCodeReview-2026-08-22.md → app/models/dashboard.py
- `Record Author FK ON DELETE SET NULL` --references--> `Record`  [EXTRACTED]
  docs/reviews/SecurityQualityReport-2026-08-23.md → app/models/record.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Schema-as-Data Architecture** — agents_custom_schema_engine, agents_json_record_storage, agents_reference_typed_relations, readme_in_memory_record_tradeoff [EXTRACTED 1.00]
- **v0.7.0 Security Hardening Controls** — readme_csrf_protection, readme_login_rate_limiting, docs_reviews_claudereview_2026_08_22_security_headers, docs_reviews_opencodereview_2026_08_22_api_token_expiry_throttling [EXTRACTED 1.00]
- **v0.7.1 Review Bugfixes** — docs_reviews_securityqualityreport_2026_08_23_user_delete_set_null, docs_reviews_securityqualityreport_2026_08_23_decimal_nonfinite_guard, docs_reviews_securityqualityreport_2026_08_23_ref_target_lock, docs_reviews_securityqualityreport_2026_08_23_dashboard_view_headers, docs_reviews_securityqualityreport_2026_08_23_safe_next_backslash [EXTRACTED 1.00]
- **Dual-Mode HTMX Modal and Full-Page Forms** — app_templates_fragment_template, app_templates_base_modal_dialogs, app_templates_attributes_form_template, app_templates_entities_form_template [INFERRED 0.85]
- **CSRF-Protected POST Form Templates** — app_templates__csrf_csrf_hidden_input, app_templates_backup_template, app_templates_base_template, app_templates_login_template, app_templates_attributes_form_template, app_templates_dashboard_config_template, app_templates_dashboard_widget_form_template, app_templates_entities_detail_template, app_templates_entities_form_template [EXTRACTED 1.00]
- **HTMX Modal Dialog Pattern** — app_templates_records_list_template, app_templates_records_import_template, app_templates_users_list_template, app_templates_users_form_template [INFERRED 0.85]
- **Saved Views Creation and Rendering Flow** — app_templates_views_list_template, app_templates_views_choose_entity_template, app_templates_views_form_template, app_templates_views_detail_template, app_templates_views_detail_body_template [INFERRED 0.95]
- **Progressive Enhancement with No-JS Fallbacks** — app_templates_records_form_multi_ref_widget, app_templates_records_import_template, app_templates_users_form_template, app_templates_views_detail_body_advanced_filter_bar [INFERRED 0.85]

## Communities (99 total, 31 thin omitted)

### Community 0 - "Vendored HTMX Library"
Cohesion: 0.08
Nodes (105): A(), Ae(), an(), at(), B(), Be(), bn(), bt() (+97 more)

### Community 1 - "Entity Schema Engine"
Cohesion: 0.09
Nodes (77): DataType, AttributeCreate, EntityCreate, add_attribute(), create_entity(), get_entity_with_attributes(), ref_graph(), _reload() (+69 more)

### Community 2 - "Calculated View Columns"
Cohesion: 0.06
Nodes (63): _calculated_spec(), concat_expr_from_parts(), concat_references(), evaluate_formula(), formula_references(), FormulaError, parse_concat(), parse_formula() (+55 more)

### Community 3 - "RBAC and Route Auth"
Cohesion: 0.07
Nodes (56): require_capability(), _dependency(), has_capability(), redirect_with_flash(), http_exception_handler(), delete_view(), update_view(), _attribute_from_form() (+48 more)

### Community 4 - "Saved View Row Builder"
Cohesion: 0.07
Nodes (28): Record, _apply_filters(), passes(), _apply_sort(), _base_columns(), _build_reverse_index(), build_view_rows(), _cached_entity_records() (+20 more)

### Community 5 - "Record Form and Routes"
Cohesion: 0.07
Nodes (30): parse_form(), to_list(), clone_record_page(), create_record_post(), delete_record_post(), edit_record_page(), export_records(), get_live_record() (+22 more)

### Community 6 - "Record Route HTTP Tests"
Cohesion: 0.07
Nodes (53): _seed_link_server(), _seed_record(), _seed_reference_many(), _seed_server(), _target(), test_clone_form_submit_creates_a_record_and_keeps_the_return_target(), test_clone_record_page_404(), test_clone_record_page_carries_the_return_target() (+45 more)

### Community 7 - "Saved View Route Tests"
Cohesion: 0.07
Nodes (49): _checkbox_is_checked(), _create_view(), _seed_server(), _seed_with_references(), test_create_view(), test_create_view_malformed_column_values_ignored(), test_create_view_missing_entity_404(), test_create_view_requires_name() (+41 more)

### Community 8 - "Backup and Restore"
Cohesion: 0.07
Nodes (19): backup_page(), BackupRestoreError, _db_path(), download_backup(), _extract_database(), _is_valid_database(), restore_backup(), _snapshot_before_restore() (+11 more)

### Community 9 - "MCP Server Tooling"
Cohesion: 0.09
Nodes (28): build_mcp_server(), create_attribute(), create_entity(), create_record(), create_view(), dashboard_stats(), delete_attribute(), delete_entity() (+20 more)

### Community 10 - "Record Query and Views"
Cohesion: 0.10
Nodes (43): view_records(), list_records(), apply_config(), _cells(), _rows_by_name(), test_base_link_column_provides_hrefs(), test_build_view_graph(), test_filter_gt_with_uncoercible_value_excludes() (+35 more)

### Community 11 - "Dashboard Widgets and Routes"
Cohesion: 0.11
Nodes (27): DashboardWidget, create_widget(), dashboard(), dashboard_config(), delete_widget(), edit_widget_page(), _field_options(), index() (+19 more)

### Community 12 - "API Token Service"
Cohesion: 0.11
Nodes (29): ApiToken, delete_token(), generate_token(), _hash(), list_all_tokens(), list_tokens_for_user(), revoke_token(), verify_token() (+21 more)

### Community 13 - "Schema Update and Conversion"
Cohesion: 0.09
Nodes (23): AttributeUpdate, _build_config(), _conversion_targets(), delete_attribute(), delete_entity(), _next_sort_order(), permitted_data_types(), _record_values() (+15 more)

### Community 14 - "Client UI JavaScript"
Cohesion: 0.07
Nodes (33): applyFilter(), applyTokenFilter(), csrfHeader(), done(), fallback(), fallbackCopy(), gridStateFor(), initAdvancedFilter() (+25 more)

### Community 16 - "User Management and Deletion"
Cohesion: 0.15
Nodes (30): Role, _active_admin_count(), change_password(), create_user(), delete_user(), update_user(), UserError, username_exists() (+22 more)

### Community 17 - "Alembic Schema Migrations"
Cohesion: 0.07
Nodes (12): upgrade(), upgrade(), upgrade(), upgrade(), downgrade(), upgrade(), upgrade(), upgrade() (+4 more)

### Community 18 - "App Config and Flash"
Cohesion: 0.07
Nodes (5): safe_next(), _datetime_display(), _datetime_local(), _icon_class(), _safe_url()

### Community 19 - "Attribute Model and Config"
Cohesion: 0.10
Nodes (18): Attribute, active_attributes(), best_effort_coerce(), _canonical_key_tuple(), canonical_key_values(), coerce_attribute_value(), _coerce_reference(), _display_cell() (+10 more)

### Community 20 - "Record User View Templates"
Cohesion: 0.07
Nodes (40): Multi-Reference Chip Selector Widget, Record Form Template, Record CSV Import Template, Records List Template, User Form Template, Users List Template, Choose Entity for New View Template, HTMX Advanced Filter Builder Bar (+32 more)

### Community 21 - "Docker Compose Config"
Cohesion: 0.05
Nodes (37): INFRAMP_ADMIN_DISPLAY_NAME, INFRAMP_ADMIN_PASSWORD, INFRAMP_ADMIN_USERNAME, INFRAMP_ALLOWED_HOSTS, INFRAMP_APP_NAME, INFRAMP_BASE_URL, INFRAMP_COOKIE_SECURE, INFRAMP_DATA_DIR (+29 more)

### Community 22 - "Advanced View Filter Tests"
Cohesion: 0.13
Nodes (34): _advanced_view(), _names(), _seed(), test_active_filter_row_has_label_badge(), test_add_enum_filter(), test_add_quick_filter(), test_add_typed_filter(), test_boolean_filter() (+26 more)

### Community 23 - "Dashboard Widget Route Tests"
Cohesion: 0.09
Nodes (19): _seed_server(), test_color_is_ignored_for_table_widgets(), test_create_count_widget(), test_create_table_widget(), test_create_widget_accepts_legacy_width_tokens(), test_create_widget_defaults_to_half_width(), test_create_widget_invalid_width_defaults_to_half(), test_create_widget_out_of_range_width_defaults_to_half() (+11 more)

### Community 24 - "Record Service CRUD Validation"
Cohesion: 0.14
Nodes (25): create_record(), _field_errors(), RecordError, soft_delete_record(), update_record(), test_create_and_soft_delete(), test_create_record_excludes_inactive_attributes(), test_enum_membership_is_enforced() (+17 more)

### Community 25 - "Database Engine and Models"
Cohesion: 0.20
Nodes (5): Base, Entity, TimestampMixin, View, create_view()

### Community 26 - "GHCR Container Publish Workflow"
Cohesion: 0.07
Nodes (28): tag, jobs, publish, name, on, workflow_dispatch, permissions, contents (+20 more)

### Community 27 - "CSRF Middleware Protection"
Cohesion: 0.09
Nodes (7): csrf_token_for(), CSRFMiddleware, _form_field(), _reject(), _request_settings(), SecurityHeadersMiddleware, settings()

### Community 28 - "Review Hardening Regression Tests"
Cohesion: 0.10
Nodes (11): _csrf_for(), _mcp_call(), _mcp_session(), test_dashboard_survives_orphaned_view_id(), test_datetime_strips_timezone_to_naive_utc(), test_mcp_list_dashboard_widgets_returns_width(), test_post_with_header_token_succeeds(), test_post_with_valid_form_token_succeeds() (+3 more)

### Community 29 - "Value Coercion and Decimal"
Cohesion: 0.15
Nodes (19): coerce_value(), ValidationError, _coerce_filter_target(), Decimal Non-Finite Rejection and Sort Guard, test_integer_rejects_non_integral_decimal(), test_integer_rejects_non_integral_float(), test_boolean_coercion(), test_date_coercion() (+11 more)

### Community 30 - "MCP Auth and Tool Tests"
Cohesion: 0.24
Nodes (21): _call(), _create_user_via_web(), _mint(), _result(), _seed_entity(), _session(), test_admin_full_access(), test_deleted_records_are_not_reachable() (+13 more)

### Community 31 - "Button Color Contrast Tests"
Cohesion: 0.12
Nodes (15): _contrast_ratio(), _relative_luminance(), _seed_copy_attribute_grid(), _seed_server(), test_danger_fill_and_icon_share_one_hover_red(), test_delete_icon_reds_keep_3_to_1_contrast_in_both_themes(), test_entity_detail_button_colors(), test_grid_action_icons_carry_the_color_classes() (+7 more)

### Community 32 - "App Factory and Healthz"
Cohesion: 0.09
Nodes (10): Lifespan Admin Seeding, build_engine(), create_app(), unhandled_exception_handler(), test_mcp_readyz_disabled(), test_readyz_is_503_with_broken_database(), test_mcp_disabled_flag(), test_cookie_secure_when_base_url_is_https() (+2 more)

### Community 33 - "Schema Service Edge Tests"
Cohesion: 0.19
Nodes (20): EntityUpdate, update_entity(), _attribute_with_records(), _stored_type(), test_link_to_text_allowed_with_records(), test_other_conversions_still_rejected_with_records(), test_permitted_data_types_with_records(), test_soft_deleted_records_do_not_block_a_type_change() (+12 more)

### Community 34 - "CSV Reference and Validation"
Cohesion: 0.11
Nodes (12): _signing_key(), _resolve_reference_cell(), _CSVAttr, _StubAttr, _StubEntity, _StubRow, test_desc_sort_value_less_records_still_last(), test_descending_sort_keeps_type_tiers() (+4 more)

### Community 35 - "Dashboard Sum Widget Tests"
Cohesion: 0.08
Nodes (22): _seed_cost_server(), test_a_widget_with_a_stale_mismatched_entity_follows_its_view(), test_changing_a_widget_away_from_sum_clears_its_field(), test_create_sum_widget_totals_the_field(), test_edit_form_preselects_a_view_column(), test_edit_form_shows_the_stored_color_and_clearing_removes_it(), test_edit_page_preselects_the_sum_field(), test_invalid_color_is_rejected() (+14 more)

### Community 36 - "Numeric Aggregation Helpers"
Cohesion: 0.12
Nodes (9): aggregate(), format_total(), is_numeric_attribute(), to_decimal(), build_totals(), _match_reference(), _match_scalar(), _scalar_equal() (+1 more)

### Community 37 - "Admin Seeding and Lifespan"
Cohesion: 0.10
Nodes (4): seed_admin(), _valid_seed_password(), lifespan(), test_seed_admin_generates_password_and_is_idempotent()

### Community 38 - "CSV Import and Parsing"
Cohesion: 0.20
Nodes (17): import_record_rows(), parse_csv_upload(), _title_index(), test_import_all_or_nothing_on_row_error(), test_import_duplicate_key_rows_in_file_update_sequentially(), test_import_empty_rows_skipped(), test_import_legacy_duplicate_keys_update_newest(), test_import_matches_columns_by_name_and_slug() (+9 more)

### Community 39 - "September Review Hardening Tests"
Cohesion: 0.17
Nodes (15): client(), _csrf_client(), _login(), _raw_client(), _session_token(), test_admin_reset_invalidates_target_users_sessions(), test_authenticated_html_is_no_store(), test_csrf_exemption_is_exact_login_path_not_prefix() (+7 more)

### Community 40 - "GitHub Actions CI Workflow"
Cohesion: 0.11
Nodes (20): name, needs, runs-on, steps, jobs, docker, test, name (+12 more)

### Community 41 - "Architecture and Review Docs"
Cohesion: 0.11
Nodes (11): Claude Code Review (2026-08-22), INFRAMP_SECRET_KEY Unused Config Finding, API Token Expiry and last_used_at Throttling, OpenCode Security, Performance, UI & Quality Audit (2026-08-22), MANAGE_BACKUP Capability Migration, SQLite Concurrency Pragmas and Composite Index, Reference Target and Cardinality Lock, Security & Quality Review Report (2026-08-23) (+3 more)

### Community 42 - "Settings and Cookie Config"
Cohesion: 0.12
Nodes (3): Settings, _CsrfClient, _prepare_db()

### Community 43 - "CSV Export Formatting"
Cohesion: 0.16
Nodes (11): _canonical_from_values(), _export_cell(), export_records_csv(), export_view_csv(), _safe_cell(), _write_csv(), _parse(), test_export_records_csv_missing_values_are_empty() (+3 more)

### Community 44 - "Data Grid Layout Tests"
Cohesion: 0.16
Nodes (13): _seed(), _seed_numeric(), test_dashboard_config_actions_column_precedes_the_data(), test_dashboard_widget_grid_aligns_numeric_columns(), test_data_grid_pages_scroll_inside_the_grid(), test_entities_grid_actions_column_is_first(), test_entity_detail_actions_column_precedes_the_data(), test_records_grid_actions_column_is_first() (+5 more)

### Community 45 - "HTMX Modal Fragment Tests"
Cohesion: 0.13
Nodes (7): _seed_entity(), test_htmx_create_attribute_success_returns_hx_redirect(), test_htmx_get_attribute_form_returns_fragment(), test_htmx_get_entity_form_returns_fragment(), test_htmx_new_attribute_form_has_explicit_hx_post_url(), test_non_htmx_still_renders_full_page(), test_required_fields_are_marked_with_asterisk()

### Community 46 - "Pytest Session and Fixtures"
Cohesion: 0.13
Nodes (6): build_session_factory(), admin_password(), db_session(), engine(), login(), raw_client()

### Community 48 - "Server Session Management"
Cohesion: 0.22
Nodes (8): create_session(), delete_expired_sessions(), delete_session(), delete_user_sessions(), _hash_token(), resolve_user(), utcnow(), AuthSession

### Community 49 - "Auth Login and Password Routes"
Cohesion: 0.16
Nodes (9): get_settings(), change_password_page(), change_password_post(), login(), login_page(), logout(), _same_origin(), effective_client_ip() (+1 more)

### Community 50 - "User Model and Routes"
Cohesion: 0.32
Nodes (10): User, _coerce_role(), create_user_post(), delete_user_post(), edit_user_page(), new_user_page(), update_user_post(), users_index() (+2 more)

### Community 51 - "API Token Management Routes"
Cohesion: 0.22
Nodes (9): _admin_context(), api_token_create(), api_token_delete(), api_token_revoke(), api_tokens_index(), _expiry_for(), my_token_create(), my_tokens_index() (+1 more)

### Community 52 - "Core Layout and Dashboard Templates"
Cohesion: 0.26
Nodes (17): CSRF Hidden Input Partial (_csrf.html), grid_cell Jinja Macro (_macros.html), Attribute Form Template (attributes/form.html), Attribute Form Field Toggle Script (attributes/form.html), Backup & Restore Template (backup.html), Global Modal and Confirm Dialogs (base.html), Pre-Paint Theme & UI State Script (base.html), Base Layout Template (base.html) (+9 more)

### Community 53 - "Record Title and Schemas"
Cohesion: 0.18
Nodes (7): build_record_titles(), title_attribute(), test_build_record_titles(), test_build_record_titles_falls_back_to_a_link_value(), test_build_record_titles_key_partial_and_empty(), test_build_record_titles_uses_composite_entity_key(), test_title_attribute_returns_first_text()

### Community 54 - "Bug Report Issue Template"
Cohesion: 0.13
Nodes (14): description, label, placeholder, value, body, attributes, id, type (+6 more)

### Community 55 - "Sortable Grid Markup Tests"
Cohesion: 0.21
Nodes (9): _seed_entity_with_record(), test_attributes_grid_reorderable_but_not_sortable(), test_dashboard_config_table_reorderable_but_not_sortable(), test_dashboard_widget_tables_are_sortable(), test_entities_list_is_sortable(), test_records_and_view_detail_grids_are_full_width(), test_records_list_is_sortable(), test_view_detail_grid_is_sortable() (+1 more)

### Community 56 - "Argon2id Password Hashing"
Cohesion: 0.23
Nodes (6): hash_password(), verify_password(), test_hash_is_not_plaintext(), test_verify_correct_password(), test_verify_malformed_hash_is_false(), test_verify_wrong_password()

### Community 58 - "Auth Route HTTP Tests"
Cohesion: 0.18
Nodes (3): _safe_next(), test_safe_next_accepts_relative_paths(), test_safe_next_rejects_open_redirect_payloads()

### Community 59 - "Feature Request Issue Template"
Cohesion: 0.15
Nodes (12): description, label, body, attributes, id, type, validations, description (+4 more)

### Community 61 - "Dashboard Table Widget Tests"
Cohesion: 0.27
Nodes (8): _add_table_widget(), _seed_link_server(), test_table_widget_is_not_a_stat_card(), test_table_widget_link_cell_without_a_value_is_plain_text(), test_table_widget_renders_link_as_anchor_and_copy_button(), test_table_widget_with_view_renders_link_as_anchor_and_copy_button(), test_table_widget_without_copy_flag_has_no_copy_button(), test_widget_cells_match_the_records_and_view_grids()

### Community 62 - "Typed Sort Value Keys"
Cohesion: 0.22
Nodes (6): list_records(), _mcp_sort_value(), _paginate(), sort_value(), test_sort_value_handles_mixed_types(), test_sort_value_treats_non_finite_as_text()

### Community 63 - "RBAC Permission HTTP Tests"
Cohesion: 0.39
Nodes (5): _create_user(), _seed_entity(), test_maintainer_can_create_but_not_delete(), test_maintainer_cannot_manage_schema_or_users(), test_viewer_is_read_only()

### Community 64 - "Dependabot Dependency Updates"
Cohesion: 0.25
Nodes (7): interval, updates, directory, open-pull-requests-limit, package-ecosystem, schedule, version

### Community 65 - "In-Page Confirm Dialog Tests"
Cohesion: 0.36
Nodes (4): _seed(), test_entity_detail_uses_inpage_confirms(), test_records_page_uses_inpage_confirm(), test_users_views_config_use_inpage_confirms()

### Community 66 - "Attribute Type Conversion Tests"
Cohesion: 0.25
Nodes (6): _seed_panel_attribute(), test_attribute_form_disables_unconvertible_types_with_records(), test_attribute_form_offers_every_type_without_records(), test_text_to_link_conversion_rejected_when_a_record_is_not_a_url(), test_text_to_link_conversion_with_records(), _type_options()

### Community 68 - "CSV Formula Unmarking Tests"
Cohesion: 0.33
Nodes (4): _unmark_formula_cell(), test_export_import_tab_roundtrip(), test_unmark_strips_tab_marker(), test_unmark_formula_cell_only_strips_marker_shape()

### Community 70 - "Attribute Drag Reorder Tests"
Cohesion: 0.40
Nodes (5): _seed_three_attributes(), test_entity_detail_has_drag_reorder_ui(), test_reorder_attributes(), test_reorder_attributes_invalid_order(), test_reorder_attributes_non_integer_order()

### Community 72 - "Project Documentation Guides"
Cohesion: 0.67
Nodes (4): Contributing Guide, Development Guide, InfraMP, Security Policy

### Community 75 - "Composite Keys and CSV"
Cohesion: 0.67
Nodes (3): Composite Entity Keys, CSV Formula Injection Guard, CSV Import and Export

### Community 76 - "Dashboard and Saved Views"
Cohesion: 0.67
Nodes (3): Dashboard View Table Header Normalization, Configurable Dashboard Widgets, Saved Views

## Knowledge Gaps
- **32 isolated node(s):** `infra-mp`, `Composite Entity Keys`, `Lifespan Admin Seeding`, `Release and Container Publishing Process`, `Configurable Dashboard Widgets` (+27 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 723 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **31 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `User Model and Routes` to `Entity Schema Engine`, `RBAC and Route Auth`, `Record Form and Routes`, `Backup and Restore`, `MCP Server Tooling`, `Dashboard Widgets and Routes`, `API Token Service`, `User Management and Deletion`, `App Config and Flash`, `Attribute Model and Config`, `Database Engine and Models`, `Review Hardening Regression Tests`, `MCP Auth and Tool Tests`, `Admin Seeding and Lifespan`, `September Review Hardening Tests`, `User Management HTTP Tests`, `Server Session Management`, `Auth Login and Password Routes`, `API Token Management Routes`, `Auth Dependencies and Permissions`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 147 inferred relationships involving `DataType` (e.g. with `Attribute` and `_attribute_from_form()`) actually correct?**
  _`DataType` has 147 INFERRED edges - model-reasoned connections that need verification._
- **What connects `infra-mp`, `Composite Entity Keys`, `Lifespan Admin Seeding` to the rest of the system?**
  _32 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Vendored HTMX Library` be split into smaller, more focused modules?**
  _Cohesion score 0.07996406109613657 - nodes in this community are weakly interconnected._
- **Why does `DataType` connect `Entity Schema Engine` to `Calculated View Columns`, `RBAC and Route Auth`, `Saved View Row Builder`, `Record Form and Routes`, `MCP Server Tooling`, `Record Query and Views`, `Schema Update and Conversion`, `User Management and Deletion`, `Attribute Model and Config`, `Advanced View Filter Tests`, `Record Service CRUD Validation`, `Database Engine and Models`, `Review Hardening Regression Tests`, `Value Coercion and Decimal`, `MCP Auth and Tool Tests`, `Schema Service Edge Tests`, `CSV Reference and Validation`, `Numeric Aggregation Helpers`, `Admin Seeding and Lifespan`, `CSV Import and Parsing`, `September Review Hardening Tests`, `CSV Export Formatting`, `Pytest Session and Fixtures`, `Record Title and Schemas`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 89 inferred relationships involving `User` (e.g. with `get_current_user()` and `require_capability()`) actually correct?**
  _`User` has 89 INFERRED edges - model-reasoned connections that need verification._
- **Should `Entity Schema Engine` be split into smaller, more focused modules?**
  _Cohesion score 0.09003359462486002 - nodes in this community are weakly interconnected._