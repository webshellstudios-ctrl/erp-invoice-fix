# API Reference (generated from the running app's route table)

Source: `GET http://localhost:8001/openapi.json` captured on the preview pod, 2026-12-14. Code location is matched by handler function name; where several functions share a name, the first match is shown and `(+N defs)` flags duplicates — confirm in code.

Legend: `*` = required. **Auth** = what FastAPI declares. `Bearer` means the route depends on an HTTPBearer security scheme (JWT). `None declared` means no auth dependency is visible in the OpenAPI schema — the handler may still check a token manually; **verify before relying on it**.

Totals: 1037 operations across 879 paths. Auth breakdown: Bearer: 979, None declared: 58

## `/api/accounting-vouchers` (9)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/accounting-vouchers | get_accounting_vouchers | Bearer | voucher_type, status, start_date, end_date, search, limit, skip | — | JSON (untyped dict/list) | backend/server.py:36391 |
| POST | /api/accounting-vouchers | create_accounting_voucher | Bearer | — | server__VoucherCreate__2: voucher_type*, date*, line_items*, narration, reference_number, reference_date, reference_doc_type, reference_doc_id, party_gstin, place_of_supply, supply_type | JSON (untyped dict/list) | backend/server.py:36462 |
| GET | /api/accounting-vouchers/summary/stats | get_accounting_voucher_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:36728 |
| GET | /api/accounting-vouchers/types | get_accounting_voucher_types | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:36385 |
| GET | /api/accounting-vouchers/{voucher_id} | get_accounting_voucher_detail | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:36440 |
| PUT | /api/accounting-vouchers/{voucher_id} | update_accounting_voucher | Bearer | — | server__VoucherCreate__2: voucher_type*, date*, line_items*, narration, reference_number, reference_date, reference_doc_type, reference_doc_id, party_gstin, place_of_supply, supply_type | JSON (untyped dict/list) | backend/server.py:36537 |
| DELETE | /api/accounting-vouchers/{voucher_id} | delete_accounting_voucher | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:36582 |
| POST | /api/accounting-vouchers/{voucher_id}/approve | approve_accounting_voucher | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:36607 |
| POST | /api/accounting-vouchers/{voucher_id}/reject | reject_accounting_voucher | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:36675 |

## `/api/accounting` (32)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/accounting/ap-aging | get_ap_aging_report | Bearer | as_of_date, store_id | — | JSON (untyped dict/list) | backend/server.py:21344 |
| GET | /api/accounting/ar-aging | get_ar_aging_report | Bearer | as_of_date, store_id | — | JSON (untyped dict/list) | backend/server.py:21216 |
| GET | /api/accounting/balance-sheet | get_balance_sheet | Bearer | as_of_date, store_id | — | JSON (untyped dict/list) | backend/server.py:20730 (+1 defs) |
| GET | /api/accounting/bank-ledger | get_bank_ledger | Bearer | start_date, end_date, bank_name | — | JSON (untyped dict/list) | backend/server.py:37712 |
| GET | /api/accounting/cash-flow | get_cash_flow_statement | Bearer | start_date, end_date, store_id | — | JSON (untyped dict/list) | backend/server.py:20837 (+1 defs) |
| GET | /api/accounting/cash-ledger | get_cash_ledger | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:37651 |
| GET | /api/accounting/central-ledger | get_central_ledger | Bearer | start_date, end_date, entry_type, party_type, party_id, limit | — | JSON (untyped dict/list) | backend/server.py:37229 |
| GET | /api/accounting/chart-of-accounts | get_chart_of_accounts | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:20610 |
| GET | /api/accounting/creditor-ledger | get_creditor_ledger | Bearer | supplier_id | — | JSON (untyped dict/list) | backend/server.py:37331 |
| GET | /api/accounting/creditor-ledger/{supplier_id}/transactions | get_creditor_transactions | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:37362 |
| GET | /api/accounting/debtor-ledger | get_debtor_ledger | Bearer | customer_id | — | JSON (untyped dict/list) | backend/server.py:37275 |
| GET | /api/accounting/debtor-ledger/{customer_id}/transactions | get_debtor_transactions | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:37306 |
| GET | /api/accounting/expense-report | get_expense_report | Bearer | start_date, end_date, store_id | — | JSON (untyped dict/list) | backend/server.py:21471 |
| GET | /api/accounting/export/{ledger_type}/{format} | export_ledger | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:38058 |
| GET | /api/accounting/general-ledger | get_general_ledger | Bearer | start_date, end_date, account_code, store_id | — | JSON (untyped dict/list) | backend/server.py:21050 |
| GET | /api/accounting/income-statement | get_income_statement | Bearer | start_date, end_date, store_id | — | JSON (untyped dict/list) | backend/server.py:20615 |
| GET | /api/accounting/payment-ledger | get_payment_ledger | Bearer | start_date, end_date, supplier_id | — | JSON (untyped dict/list) | backend/server.py:37421 |
| POST | /api/accounting/payments | create_payment | Bearer | — | Body_create_payment_api_accounting_payments_post: supplier_id*, amount*, payment_mode, invoice_id, notes, date | JSON (untyped dict/list) | backend/server.py:37522 |
| GET | /api/accounting/purchase-ledger | get_purchase_ledger | Bearer | start_date, end_date, supplier_id | — | JSON (untyped dict/list) | backend/server.py:37774 |
| GET | /api/accounting/receipt-ledger | get_receipt_ledger | Bearer | start_date, end_date, customer_id | — | JSON (untyped dict/list) | backend/server.py:37387 |
| POST | /api/accounting/receipts | create_receipt | Bearer | — | Body_create_receipt_api_accounting_receipts_post: customer_id*, amount*, payment_mode, invoice_id, notes, date | JSON (untyped dict/list) | backend/server.py:37455 |
| GET | /api/accounting/reports/balance-sheet | get_balance_sheet | Bearer | as_of_date | — | JSON (untyped dict/list) | backend/server.py:20730 (+1 defs) |
| GET | /api/accounting/reports/cash-flow | get_cash_flow_statement | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:20837 (+1 defs) |
| GET | /api/accounting/reports/day-book | get_day_book | Bearer | date | — | JSON (untyped dict/list) | backend/server.py:36767 (+1 defs) |
| GET | /api/accounting/reports/ledger/{account_name} | get_account_ledger | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/routes/accounting_reports.py:311 |
| GET | /api/accounting/reports/profit-loss | get_profit_loss_statement | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/routes/accounting_reports.py:154 |
| GET | /api/accounting/reports/trial-balance | get_trial_balance | Bearer | as_of_date | — | JSON (untyped dict/list) | backend/server.py:20953 (+2 defs) |
| GET | /api/accounting/sales-ledger | get_sales_ledger | Bearer | start_date, end_date, customer_id | — | JSON (untyped dict/list) | backend/server.py:37835 |
| GET | /api/accounting/settings | get_accounting_settings | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:37897 |
| PUT | /api/accounting/settings | update_accounting_settings | Bearer | opening_cash_balance, opening_bank_balance, financial_year_start | — | JSON (untyped dict/list) | backend/server.py:37915 |
| GET | /api/accounting/summary | get_accounting_summary | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:37589 |
| GET | /api/accounting/trial-balance | get_trial_balance | Bearer | as_of_date, store_id | — | JSON (untyped dict/list) | backend/server.py:20953 (+2 defs) |

## `/api/admin` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/admin/my-grantable-permissions | get_my_grantable_permissions | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:3983 |
| GET | /api/admin/permission-hierarchy | get_permission_hierarchy | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4029 |
| POST | /api/admin/restore-backup | restore_backup | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17765 (+1 defs) |

## `/api/agent-collaboration` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/agent-collaboration/daily-maintenance | trigger_daily_maintenance | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25062 |
| GET | /api/agent-collaboration/dashboard | get_collaboration_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24997 |
| GET | /api/agent-collaboration/tasks | get_collaboration_tasks | Bearer | status, limit | — | JSON (untyped dict/list) | backend/server.py:25045 |
| GET | /api/agent-collaboration/workflows | get_available_workflows | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25013 (+1 defs) |
| POST | /api/agent-collaboration/workflows/{workflow_name}/execute | execute_collaboration_workflow | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25028 |

## `/api/agreement-templates` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/agreement-templates | get_agreement_templates | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:21709 |

## `/api/ai-agent` (12)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/ai-agent/chat/message | send_chat_message | Bearer | — | Body_send_chat_message_api_ai_agent_chat_message_post: session_id, message*, chat_type, model, include_context | JSON (untyped dict/list) | backend/training_system.py:553 (+3 defs) |
| GET | /api/ai-agent/chat/sessions | list_chat_sessions | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:32743 (+1 defs) |
| POST | /api/ai-agent/chat/sessions | create_chat_session | Bearer | — | CreateChatSessionRequest: chat_type | JSON (untyped dict/list) | backend/server.py:32761 (+1 defs) |
| GET | /api/ai-agent/chat/sessions/{session_id} | get_chat_session | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32781 (+1 defs) |
| DELETE | /api/ai-agent/chat/sessions/{session_id} | delete_chat_session | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32791 (+1 defs) |
| GET | /api/ai-agent/context | get_business_context | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32880 (+1 defs) |
| GET | /api/ai-agent/dashboard | get_ai_agent_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32684 |
| GET | /api/ai-agent/insights | list_ai_insights | Bearer | unread_only, limit | — | JSON (untyped dict/list) | backend/server.py:32703 |
| POST | /api/ai-agent/insights/generate | generate_ai_insights | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32692 |
| PUT | /api/ai-agent/insights/{insight_id}/dismiss | dismiss_insight | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32733 (+1 defs) |
| PUT | /api/ai-agent/insights/{insight_id}/read | mark_insight_read | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32723 (+1 defs) |
| POST | /api/ai-agent/poster/generate | generate_ai_poster | Bearer | — | Body_generate_ai_poster_api_ai_agent_poster_generate_post: prompt*, style, format, image_model, include_business_name, colors | JSON (untyped dict/list) | backend/server.py:32841 |

## `/api/ai-agents` (12)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/ai-agents/available | get_available_agents | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27580 |
| GET | /api/ai-agents/available-llms | get_available_llms | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27601 |
| GET | /api/ai-agents/collaboration/active | get_active_collaborations | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27739 (+1 defs) |
| GET | /api/ai-agents/collaboration/history | get_collaboration_history | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:27722 (+1 defs) |
| GET | /api/ai-agents/knowledge-base | get_knowledge_base | Bearer | category | — | JSON (untyped dict/list) | backend/server.py:27866 |
| POST | /api/ai-agents/voice/process | process_voice_command | Bearer | — | Body_process_voice_command_api_ai_agents_voice_process_post: audio*, agent_type, conversation_id, preferred_model | JSON (untyped dict/list) | backend/server.py:27755 |
| POST | /api/ai-agents/{agent_type}/collaborate | agent_collaborate | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:27634 |
| GET | /api/ai-agents/{agent_type}/conversations | get_agent_conversations | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:27516 |
| POST | /api/ai-agents/{agent_type}/learn | teach_agent | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:27548 |
| GET | /api/ai-agents/{agent_type}/memory | get_agent_memory | Bearer | limit, memory_type | — | JSON (untyped dict/list) | backend/server.py:27451 |
| DELETE | /api/ai-agents/{agent_type}/memory/{memory_id} | delete_agent_memory | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27498 |
| POST | /api/ai-agents/{agent_type}/process | process_agent_request | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:27397 |

## `/api/ai-developer` (14)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/ai-developer/analyze-error/{error_id} | analyze_error_with_llm | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26789 (+1 defs) |
| POST | /api/ai-developer/auto-fix-all | auto_fix_all_errors | Bearer | severity_threshold, confidence_threshold | — | JSON (untyped dict/list) | backend/error_autofix_agent.py:1134 (+1 defs) |
| POST | /api/ai-developer/autonomous-fix/{error_id} | autonomous_fix_error | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26813 (+2 defs) |
| GET | /api/ai-developer/errors | get_ai_developer_errors | Bearer | severity, category, limit | — | JSON (untyped dict/list) | backend/server.py:26691 |
| GET | /api/ai-developer/fix-history | get_fix_history | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:26837 (+1 defs) |
| POST | /api/ai-developer/fix/{error_id} | trigger_ai_developer_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26722 |
| GET | /api/ai-developer/history | get_ai_developer_history | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:26751 |
| GET | /api/ai-developer/learnings | get_learnings | Bearer | category | — | JSON (untyped dict/list) | backend/server.py:26865 (+1 defs) |
| POST | /api/ai-developer/rollback/{fix_id} | rollback_fix | Bearer | — | — | JSON (untyped dict/list) | backend/ui_blink_fix_agent.py:627 (+5 defs) |
| POST | /api/ai-developer/scan | run_ai_developer_scan | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26649 |
| POST | /api/ai-developer/start | start_ai_developer_monitoring | Bearer | interval | — | JSON (untyped dict/list) | backend/server.py:26659 |
| GET | /api/ai-developer/stats | get_ai_developer_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26764 |
| GET | /api/ai-developer/status | get_ai_developer_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26639 |
| POST | /api/ai-developer/stop | stop_ai_developer_monitoring | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26681 |

## `/api/ai-prediction` (8)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/ai-prediction/apply-fix/{fix_id} | apply_prediction_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27197 |
| POST | /api/ai-prediction/auto-fix-all | auto_fix_all_predictions | Bearer | severity_threshold, dry_run | — | JSON (untyped dict/list) | backend/server.py:27211 |
| GET | /api/ai-prediction/dashboard | get_prediction_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27078 |
| POST | /api/ai-prediction/generate-fix/{prediction_id} | generate_prediction_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27172 |
| POST | /api/ai-prediction/orchestrate-all | orchestrate_all_agents | Bearer | auto_fix | — | JSON (untyped dict/list) | backend/server.py:27240 (+1 defs) |
| GET | /api/ai-prediction/predictions | get_predictions | Bearer | status, severity, limit | — | JSON (untyped dict/list) | backend/server.py:27156 (+1 defs) |
| POST | /api/ai-prediction/scan | scan_for_predictions | Bearer | scan_path | — | JSON (untyped dict/list) | backend/server.py:27089 |
| POST | /api/ai-prediction/scan-quick | quick_scan_for_predictions | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27118 |

## `/api/ai` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/ai/generate-image | generate_ai_image | Bearer | — | Body_generate_ai_image_api_ai_generate_image_post: file, prompt*, style | JSON (untyped dict/list) | backend/server.py:17227 |
| POST | /api/ai/generate-review-reply | generate_review_reply | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17171 |
| POST | /api/ai/scan-invoice | scan_invoice_with_ai | Bearer | — | Body_scan_invoice_with_ai_api_ai_scan_invoice_post: file* | JSON (untyped dict/list) | backend/server.py:14829 |

## `/api/analytics` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/analytics/dashboard | get_analytics_dashboard | Bearer | date_range | — | JSON (untyped dict/list) | backend/server.py:17969 |

## `/api/attendance` (6)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/attendance | list_attendance | Bearer | employee_id, date, status | — | JSON (untyped dict/list) | backend/server.py:9821 (+1 defs) |
| POST | /api/attendance | create_attendance | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9850 (+1 defs) |
| POST | /api/attendance/scan-barcode | scan_barcode_for_attendance | Bearer | — | Body_scan_barcode_for_attendance_api_attendance_scan_barcode_post: employee_code* | JSON (untyped dict/list) | backend/server.py:8325 |
| POST | /api/attendance/scan-id | scan_employee_id_for_attendance | Bearer | — | Body_scan_employee_id_for_attendance_api_attendance_scan_id_post: qr_data* | JSON (untyped dict/list) | backend/server.py:8237 |
| POST | /api/attendance/self-check | self_check_attendance | Bearer | — | SelfCheckRequest: action*, ip_address, device_info | JSON (untyped dict/list) | backend/server.py:10020 |
| PUT | /api/attendance/{attendance_id} | update_attendance | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9935 (+1 defs) |

## `/api/audit-trail` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/audit-trail | get_audit_trail | Bearer | entity_type, action, limit | — | JSON (untyped dict/list) | backend/server.py:4267 |

## `/api/auth` (18)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/auth/backup-codes | get_my_backup_codes | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:23114 |
| POST | /api/auth/backup-codes/generate | generate_my_backup_codes | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:23127 |
| GET | /api/auth/check-reauth | check_reauth_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:3593 |
| DELETE | /api/auth/clear-pin | clear_security_pin | Bearer | password* | — | JSON (untyped dict/list) | backend/server.py:3622 |
| POST | /api/auth/forgot-password | forgot_password | None declared | — | ForgotPasswordRequest: email* | JSON (untyped dict/list) | backend/server.py:2993 |
| POST | /api/auth/heartbeat | heartbeat | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:2827 |
| POST | /api/auth/log-security-event | log_security_event | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:3528 |
| POST | /api/auth/login | login | None declared | — | LoginRequest: email*, password* | Token | backend/server.py:2618 |
| POST | /api/auth/logout | logout | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:2798 |
| GET | /api/auth/me | get_me | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:2794 |
| POST | /api/auth/recover-with-backup-code | recover_with_backup_code | None declared | — | Body_recover_with_backup_code_api_auth_recover_with_backup_code_post: email*, backup_code* | JSON (untyped dict/list) | backend/server.py:23270 |
| POST | /api/auth/refresh | refresh_token | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:2808 |
| POST | /api/auth/register | register | None declared | — | UserCreate: email*, password*, name*, role, store_ids, permissions | JSON (untyped dict/list) | backend/server.py:2958 (+1 defs) |
| POST | /api/auth/reset-password | reset_password | None declared | — | ResetPasswordRequest: token*, new_password* | JSON (untyped dict/list) | backend/server.py:3137 |
| GET | /api/auth/security-audit-logs | get_security_audit_logs | Bearer | limit, offset, event_type | — | JSON (untyped dict/list) | backend/server.py:3564 |
| GET | /api/auth/security-status | get_security_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:3414 |
| POST | /api/auth/setup-pin | setup_security_pin | Bearer | — | PinSetup: pin*, confirm_pin* | JSON (untyped dict/list) | backend/server.py:3433 |
| POST | /api/auth/verify-reauth | verify_reauth | Bearer | — | ReAuthRequest: method*, credential* | JSON (untyped dict/list) | backend/server.py:3458 |

## `/api/auto-fix` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/auto-fix/currency/fix | auto_fix_currency_issues | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24729 |
| GET | /api/auto-fix/currency/scan | scan_currency_symbol_issues | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24709 |
| POST | /api/auto-fix/currency/scan-and-fix | scan_and_fix_currency_issues | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24754 |

## `/api/autoheal` (7)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/autoheal/alerts | get_autoheal_alerts | Bearer | limit, acknowledged | — | JSON (untyped dict/list) | backend/server.py:24033 |
| PUT | /api/autoheal/alerts/{alert_id}/acknowledge | acknowledge_alert | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:2920 (+1 defs) |
| POST | /api/autoheal/diagnose | diagnose_error | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:24067 |
| GET | /api/autoheal/reports | get_autoheal_reports | Bearer | limit, error_type, resolved | — | JSON (untyped dict/list) | backend/server.py:23953 |
| GET | /api/autoheal/reports/{report_id} | get_autoheal_report | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:23975 |
| GET | /api/autoheal/root-cause-categories | get_root_cause_categories | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26479 |
| GET | /api/autoheal/stats | get_autoheal_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:23986 |

## `/api/autonomous-dev` (7)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/autonomous-dev/analyze-codebase | autonomous_analyze_codebase | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27055 |
| POST | /api/autonomous-dev/debug | autonomous_debug | Bearer | issue_description* | — | JSON (untyped dict/list) | backend/server.py:27025 |
| POST | /api/autonomous-dev/fix-error | autonomous_fix_error | Bearer | error_description* | — | JSON (untyped dict/list) | backend/server.py:26813 (+2 defs) |
| POST | /api/autonomous-dev/implement-feature | autonomous_implement_feature | Bearer | feature_description* | — | JSON (untyped dict/list) | backend/server.py:27010 |
| POST | /api/autonomous-dev/refactor | autonomous_refactor | Bearer | refactor_description* | — | JSON (untyped dict/list) | backend/server.py:27040 |
| GET | /api/autonomous-dev/status | get_autonomous_dev_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26958 |
| POST | /api/autonomous-dev/task | submit_autonomous_task | Bearer | task_description*, task_type | — | JSON (untyped dict/list) | backend/server.py:26970 |

## `/api/autonomous-healer` (7)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/autonomous-healer/fix | trigger_auto_fix | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:27308 |
| GET | /api/autonomous-healer/health | get_system_health | Bearer | — | — | JSON (untyped dict/list) | backend/self_healing_core/health_monitor.py:424 (+3 defs) |
| POST | /api/autonomous-healer/integrity | verify_integrity | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27382 |
| POST | /api/autonomous-healer/scan | run_security_scan | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27356 |
| POST | /api/autonomous-healer/start | start_autonomous_healer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27253 |
| GET | /api/autonomous-healer/status | get_healer_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27281 |
| POST | /api/autonomous-healer/stop | stop_autonomous_healer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:27269 |

## `/api/autonomous` (13)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/autonomous/audit-log | get_audit_log | Bearer | limit, action_type, plan_id | — | JSON (untyped dict/list) | backend/server.py:28122 |
| POST | /api/autonomous/cancel/{plan_id} | cancel_plan | Bearer | — | object | JSON (untyped dict/list) | backend/autonomous_agent_system.py:794 (+1 defs) |
| POST | /api/autonomous/collaborate | create_collaboration | Bearer | — | object | JSON (untyped dict/list) | backend/autonomous_agent_system.py:1354 (+1 defs) |
| POST | /api/autonomous/collaborate/execute/{session_id} | execute_collaboration | Bearer | — | — | JSON (untyped dict/list) | backend/autonomous_agent_system.py:1426 (+1 defs) |
| GET | /api/autonomous/collaborate/{session_id} | get_collaboration_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:28313 |
| POST | /api/autonomous/confirm/{plan_id}/{step_id} | confirm_step | Bearer | — | object | JSON (untyped dict/list) | backend/autonomous_agent_system.py:763 (+1 defs) |
| POST | /api/autonomous/execute/{plan_id} | execute_plan | Bearer | auto_confirm | — | JSON (untyped dict/list) | backend/autonomous_agent_system.py:606 (+1 defs) |
| POST | /api/autonomous/feedback/{plan_id} | provide_feedback | Bearer | — | object | JSON (untyped dict/list) | backend/autonomous_agent_system.py:987 (+2 defs) |
| GET | /api/autonomous/history | get_execution_history | Bearer | limit, status | — | JSON (untyped dict/list) | backend/server.py:28097 |
| GET | /api/autonomous/learning-patterns | get_learning_patterns | Bearer | limit, min_confidence | — | JSON (untyped dict/list) | backend/server.py:28174 |
| POST | /api/autonomous/plan | create_execution_plan | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:27957 |
| GET | /api/autonomous/plan/{plan_id} | get_plan_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:28075 |
| POST | /api/autonomous/stream-chat | stream_chat_response | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:28196 |

## `/api/backup-settings` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/backup-settings | get_backup_settings | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:20244 |
| PUT | /api/backup-settings | update_backup_settings | Bearer | — | BackupSettings: auto_backup_enabled, backup_frequency, backup_time, retention_days, google_drive_connected, google_drive_folder | JSON (untyped dict/list) | backend/server.py:20264 |

## `/api/backups` (6)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/backups | get_backups | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:19951 |
| POST | /api/backups | create_backup | Bearer | — | BackupCreate: name, type | JSON (untyped dict/list) | backend/self_healing_core/rollback_manager.py:164 (+1 defs) |
| POST | /api/backups/upload | upload_backup | Bearer | mfa_code | Body_upload_backup_api_backups_upload_post: file* | JSON (untyped dict/list) | backend/server.py:20075 |
| DELETE | /api/backups/{backup_id} | delete_backup | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:20062 |
| GET | /api/backups/{backup_id}/download | download_backup | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:20018 |
| POST | /api/backups/{backup_id}/restore | restore_backup | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17765 (+1 defs) |

## `/api/barcode` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/barcode/batch | generate_batch_barcodes | Bearer | — | BatchBarcodeRequest: items*, format | JSON (untyped dict/list) | backend/server.py:18352 |
| POST | /api/barcode/generate | generate_barcode | Bearer | — | BarcodeGenerateRequest: data*, format, width, height, include_text | JSON (untyped dict/list) | backend/server.py:18280 (+1 defs) |
| POST | /api/barcode/qr | generate_qr_code | Bearer | — | QRGenerateRequest: data*, size, error_correction | JSON (untyped dict/list) | backend/server.py:18318 |

## `/api/billing` (13)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/billing/cancel | cancel_subscription | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31043 (+1 defs) |
| DELETE | /api/billing/cancel-upgrade-request | cancel_upgrade_request | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31336 |
| POST | /api/billing/change-plan | change_plan | Bearer | — | PlanChangeRequest: new_plan*, billing_cycle | JSON (untyped dict/list) | backend/server.py:31159 (+1 defs) |
| POST | /api/billing/checkout | create_checkout_session | Bearer | — | Body_create_checkout_session_api_billing_checkout_post: plan_id*, origin_url* | JSON (untyped dict/list) | backend/server.py:30767 |
| GET | /api/billing/checkout/status/{session_id} | check_checkout_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:30858 |
| GET | /api/billing/compare-plans | compare_plans | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31084 |
| GET | /api/billing/estimate-change | estimate_plan_change | Bearer | new_plan* | — | JSON (untyped dict/list) | backend/server.py:31559 |
| GET | /api/billing/history | get_billing_history | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31030 |
| GET | /api/billing/plan-change-history | get_plan_change_history | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31547 |
| GET | /api/billing/plans | get_subscription_plans | None declared | — | — | JSON (untyped dict/list) | backend/server.py:30601 |
| GET | /api/billing/subscription | get_subscription | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:30648 (+1 defs) |
| GET | /api/billing/upgrade-request-status | get_upgrade_request_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31318 |
| GET | /api/billing/usage | get_usage_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:30708 |

## `/api/body-measurements` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/body-measurements | get_body_measurements | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:38711 |
| POST | /api/body-measurements | save_body_measurement | Bearer | — | BodyMeasurementCreate: height*, chest, waist, hip, shoulder, armLength, inseam, neck, torsoLength, source, profile_name | JSON (untyped dict/list) | backend/server.py:38725 |
| DELETE | /api/body-measurements/{measurement_id} | delete_body_measurement | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:38756 |

## `/api/bogo-offers` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/bogo-offers | list_bogo_offers | Bearer | active_only | — | JSON (untyped dict/list) | backend/server.py:13039 |
| POST | /api/bogo-offers | create_bogo_offer | Bearer | — | BOGOOfferCreate: name*, buy_item_ids, buy_category_ids, buy_quantity, get_item_ids, get_quantity, get_discount_percent, valid_from*, valid_until*, usage_limit, description, active … | JSON (untyped dict/list) | backend/server.py:13053 |
| POST | /api/bogo-offers/calculate | calculate_bogo | Bearer | store_id, apply_on | array | JSON (untyped dict/list) | backend/server.py:13081 |
| PUT | /api/bogo-offers/{offer_id} | update_bogo_offer | Bearer | — | BOGOOfferCreate: name*, buy_item_ids, buy_category_ids, buy_quantity, get_item_ids, get_quantity, get_discount_percent, valid_from*, valid_until*, usage_limit, description, active … | JSON (untyped dict/list) | backend/server.py:13068 |
| DELETE | /api/bogo-offers/{offer_id} | delete_bogo_offer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:13076 |

## `/api/books` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/books/bank-book | get_bank_book | Bearer | start_date, end_date, bank_ledger_id | — | JSON (untyped dict/list) | backend/server.py:36940 (+2 defs) |
| GET | /api/books/cash-book | get_cash_book | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:36831 (+2 defs) |
| GET | /api/books/day-book | get_day_book | Bearer | date, start_date, end_date, voucher_type | — | JSON (untyped dict/list) | backend/server.py:36767 (+1 defs) |
| GET | /api/books/ledger-wise | get_ledger_wise_report | Bearer | ledger_id*, start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:37072 |
| GET | /api/books/trial-balance | get_trial_balance | Bearer | as_on_date | — | JSON (untyped dict/list) | backend/server.py:20953 (+2 defs) |

## `/api/brands` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/brands | list_brands | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11164 |
| POST | /api/brands | create_brand | Bearer | — | BrandCreate: name*, description | JSON (untyped dict/list) | backend/server.py:11170 |
| DELETE | /api/brands/{brand_id} | delete_brand | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11183 |

## `/api/card-history` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/card-history | track_card_action | Bearer | card_type*, card_id*, action* | — | JSON (untyped dict/list) | backend/server.py:3187 |
| GET | /api/card-history | get_card_history | Bearer | card_type, card_id, action, limit | — | JSON (untyped dict/list) | backend/server.py:3214 |
| GET | /api/card-history/{card_type}/{card_id} | get_specific_card_history | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:3250 |

## `/api/cart` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/cart | get_cart | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17427 |
| POST | /api/cart/add | add_to_cart | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:17439 |
| DELETE | /api/cart/clear | clear_cart | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17523 |
| DELETE | /api/cart/item/{cart_item_id} | remove_from_cart | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17501 |

## `/api/categories` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/categories | list_categories | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11140 |
| POST | /api/categories | create_category | Bearer | — | CategoryCreate: name*, description | JSON (untyped dict/list) | backend/server.py:11146 |
| DELETE | /api/categories/{category_id} | delete_category | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11159 |

## `/api/currency` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/currency/convert | convert_currency | None declared | — | Body_convert_currency_api_currency_convert_post: amount*, from_currency, to_currency* | JSON (untyped dict/list) | backend/server.py:40062 |
| GET | /api/currency/rates | get_exchange_rates | None declared | — | — | JSON (untyped dict/list) | backend/server.py:387 (+1 defs) |
| GET | /api/currency/settings | get_currency_settings | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40089 |
| PUT | /api/currency/settings | update_currency_settings | Bearer | — | Body_update_currency_settings_api_currency_settings_put: primary_currency, display_currencies, auto_convert, show_original_price | JSON (untyped dict/list) | backend/server.py:40111 |
| GET | /api/currency/supported | get_supported_currencies | None declared | — | — | JSON (untyped dict/list) | backend/server.py:40043 |

## `/api/customer-ledger` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/customer-ledger | get_customer_ledger_list | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:13968 |
| GET | /api/customer-ledger/{customer_id} | get_customer_ledger_detail | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:13995 |

## `/api/customers` (22)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/customers | list_customers | Bearer | search | — | JSON (untyped dict/list) | backend/server.py:7818 (+1 defs) |
| POST | /api/customers | create_customer | Bearer | — | CustomerCreate: name*, phone, email, address, customer_type, loyalty_enrolled, loyalty_points, loyalty_tier, vehicle_number, vehicle_make, vehicle_model, vehicle_year … | JSON (untyped dict/list) | backend/server.py:7923 (+1 defs) |
| GET | /api/customers/import/batches | get_import_batches | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:33151 |
| GET | /api/customers/import/batches/{batch_id} | get_import_batch | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:33158 |
| DELETE | /api/customers/import/batches/{batch_id} | delete_import_batch | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:33217 |
| POST | /api/customers/import/batches/{batch_id}/approve | approve_and_import_customers | Bearer | — | application/json | JSON (untyped dict/list) | backend/server.py:33206 |
| GET | /api/customers/import/batches/{batch_id}/staging | get_staging_customers | Bearer | status | — | JSON (untyped dict/list) | backend/server.py:33169 (+1 defs) |
| POST | /api/customers/import/scan | scan_document_for_customers | Bearer | — | Body_scan_document_for_customers_api_customers_import_scan_post: image_data*, source, direct_import | JSON (untyped dict/list) | backend/server.py:33111 |
| POST | /api/customers/import/scrape-url | scrape_url_for_customers | Bearer | — | Body_scrape_url_for_customers_api_customers_import_scrape_url_post: url*, direct_import, auth_type, username, password, cookies | JSON (untyped dict/list) | backend/server.py:33238 |
| PUT | /api/customers/import/staging/{staging_id} | update_staging_customer | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:33180 (+1 defs) |
| DELETE | /api/customers/import/staging/{staging_id} | delete_staging_customer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:33195 (+1 defs) |
| GET | /api/customers/import/stats | get_import_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:33231 (+1 defs) |
| POST | /api/customers/import/upload | upload_customers_file | Bearer | — | Body_upload_customers_file_api_customers_import_upload_post: file*, source, direct_import | JSON (untyped dict/list) | backend/server.py:33063 |
| POST | /api/customers/sync-ledgers | sync_customer_ledgers | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:8736 |
| GET | /api/customers/with-ledgers | list_customers_with_ledgers | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7844 |
| GET | /api/customers/{customer_id} | get_customer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7916 (+1 defs) |
| PUT | /api/customers/{customer_id} | update_customer | Bearer | — | CustomerCreate: name*, phone, email, address, customer_type, loyalty_enrolled, loyalty_points, loyalty_tier, vehicle_number, vehicle_make, vehicle_model, vehicle_year … | JSON (untyped dict/list) | backend/server.py:7980 (+1 defs) |
| DELETE | /api/customers/{customer_id} | delete_customer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7986 (+1 defs) |
| GET | /api/customers/{customer_id}/loyalty | get_customer_loyalty | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12734 (+1 defs) |
| GET | /api/customers/{customer_id}/loyalty-card | get_customer_loyalty_card | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:8037 |
| POST | /api/customers/{customer_id}/loyalty/adjust | adjust_loyalty_points | Bearer | points*, reason | — | JSON (untyped dict/list) | backend/server.py:12754 |
| GET | /api/customers/{customer_id}/membership-card | generate_membership_card_pdf | Bearer | card_size | — | JSON (untyped dict/list) | backend/server.py:19503 |

## `/api/dashboard` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/dashboard/low-stock | get_low_stock_items | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:5243 |
| GET | /api/dashboard/recent-sales | get_recent_sales | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:5235 |
| GET | /api/dashboard/stats | get_dashboard_stats | Bearer | — | — | JSON (untyped dict/list) | backend/ui_blink_fix_agent.py:757 (+7 defs) |

## `/api/discounts` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/discounts | list_all_discounts | Bearer | active_only | — | JSON (untyped dict/list) | backend/server.py:12858 |
| POST | /api/discounts/calculate-all | calculate_all_discounts | Bearer | — | DiscountCalculationRequest: cart_items*, cart_total, voucher_code, customer_id, store_id, apply_on | JSON (untyped dict/list) | backend/server.py:13337 |

## `/api/document-verification` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/document-verification | get_all_documents_for_verification | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:22356 |
| GET | /api/document-verification/notifications | get_document_notifications | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:22527 |
| GET | /api/document-verification/stats | get_document_verification_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:22399 |
| POST | /api/document-verification/{document_id}/verify | verify_document | Bearer | — | DocumentVerification: status*, expiry_date, remarks, verified_by | JSON (untyped dict/list) | backend/server.py:22465 |

## `/api/ecommerce` (23)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/ecommerce/blog/ai-generate | ai_generate_blog | Bearer | — | — | JSON (untyped dict/list) | unknown |
| POST | /api/ecommerce/blog/ai-seo-optimize/{post_id} | ai_seo_optimize | Bearer | — | — | JSON (untyped dict/list) | unknown |
| GET | /api/ecommerce/blog/posts | list_blog_posts | Bearer | status, category, skip, limit | — | JSON (untyped dict/list) | backend/server.py:35086 |
| POST | /api/ecommerce/blog/posts | create_blog | Bearer | — | BlogPostCreate: title*, content, excerpt, category, tags, featured_image, meta_title, meta_description, status, scheduled_at, generate_with_ai, ai_topic | JSON (untyped dict/list) | unknown |
| GET | /api/ecommerce/blog/posts/{post_id} | get_blog | Bearer | — | — | JSON (untyped dict/list) | unknown |
| PUT | /api/ecommerce/blog/posts/{post_id} | update_blog | Bearer | — | BlogPostUpdate: title, content, excerpt, category, tags, featured_image, meta_title, meta_description, status, scheduled_at | JSON (untyped dict/list) | unknown |
| DELETE | /api/ecommerce/blog/posts/{post_id} | delete_blog | Bearer | — | — | JSON (untyped dict/list) | unknown |
| GET | /api/ecommerce/blog/scheduler-status | get_blog_scheduler_status_endpoint | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:35452 |
| GET | /api/ecommerce/blog/seo-dashboard | get_blog_seo_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:35472 |
| GET | /api/ecommerce/business-customers | list_business_customers | Bearer | status, business_type, search, skip, limit | — | JSON (untyped dict/list) | backend/server.py:34787 |
| POST | /api/ecommerce/business-customers | create_business_customer | Bearer | — | BusinessCustomerCreate: business_name*, contact_name*, email*, phone*, gst_number, pan_number, business_type, billing_address, shipping_address, credit_limit, payment_terms | JSON (untyped dict/list) | backend/server.py:34842 |
| GET | /api/ecommerce/business-customers/{customer_id} | get_business_customer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:34894 |
| PUT | /api/ecommerce/business-customers/{customer_id} | update_business_customer | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:34921 |
| DELETE | /api/ecommerce/business-customers/{customer_id} | delete_business_customer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:34949 |
| POST | /api/ecommerce/business-customers/{customer_id}/apply-credit | apply_credit_to_order | Bearer | — | Body_apply_credit_to_order_api_ecommerce_business_customers__customer_id__apply_credit_post: order_id*, amount* | JSON (untyped dict/list) | backend/server.py:34968 |
| GET | /api/ecommerce/check-slug/{slug} | check_slug_availability | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:34741 |
| GET | /api/ecommerce/dashboard | get_ecommerce_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:35711 |
| GET | /api/ecommerce/inventory-sync-status | get_inventory_sync_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:35010 |
| GET | /api/ecommerce/orders | list_ecommerce_orders | Bearer | status, start_date, end_date, skip, limit | — | JSON (untyped dict/list) | backend/server.py:6038 (+1 defs) |
| PUT | /api/ecommerce/orders/{order_id}/status | update_order_status | Bearer | status*, tracking_number | — | JSON (untyped dict/list) | backend/server.py:35661 |
| GET | /api/ecommerce/settings | get_ecommerce_settings | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:34610 |
| PUT | /api/ecommerce/settings | update_ecommerce_settings | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:34663 |
| PUT | /api/ecommerce/store-slug | update_store_slug | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:34684 (+1 defs) |

## `/api/employee-ratings` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/employee-ratings | get_employee_ratings | Bearer | store_id, employee_id, month, year | — | JSON (untyped dict/list) | backend/server.py:19727 |
| POST | /api/employee-ratings | create_or_update_employee_rating | Bearer | — | EmployeeRatingCreate: employee_id*, store_id*, month*, year*, performance, punctuality, teamwork, communication, initiative, comments | JSON (untyped dict/list) | backend/server.py:19751 |
| GET | /api/employee-ratings/{employee_id}/history | get_employee_rating_history | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:19804 |
| DELETE | /api/employee-ratings/{rating_id} | delete_employee_rating | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:19817 |

## `/api/employees` (19)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/employees | list_employees | Bearer | store_id, include_inactive, include_unassigned | — | JSON (untyped dict/list) | backend/server.py:9094 (+1 defs) |
| POST | /api/employees | create_employee | Bearer | — | EmployeeCreate: user_id, employee_code*, name*, email, phone, store_id, department, designation, date_of_joining, date_of_birth, gender, address … | JSON (untyped dict/list) | backend/server.py:9228 (+1 defs) |
| GET | /api/employees/my-profile | get_my_employee_profile | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:10154 |
| GET | /api/employees/next-code | get_next_employee_code | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9118 |
| GET | /api/employees/{employee_id} | get_employee | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9140 (+1 defs) |
| PUT | /api/employees/{employee_id} | update_employee | Bearer | — | EmployeeCreate: user_id, employee_code*, name*, email, phone, store_id, department, designation, date_of_joining, date_of_birth, gender, address … | JSON (untyped dict/list) | backend/server.py:9262 (+1 defs) |
| DELETE | /api/employees/{employee_id} | delete_employee | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9288 (+1 defs) |
| GET | /api/employees/{employee_id}/files | list_employee_files | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9541 |
| DELETE | /api/employees/{employee_id}/files/{file_id} | delete_employee_file | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9589 |
| GET | /api/employees/{employee_id}/files/{filename} | get_employee_file | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9557 |
| GET | /api/employees/{employee_id}/full-profile | get_employee_full_profile | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9148 |
| GET | /api/employees/{employee_id}/id-card | get_employee_id_card | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:8165 |
| GET | /api/employees/{employee_id}/loan-eligibility | check_loan_eligibility | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:10819 |
| POST | /api/employees/{employee_id}/loans | request_loan | Bearer | — | LoanRequest: amount*, reason, repayment_method, repayment_months | JSON (untyped dict/list) | backend/server.py:10883 |
| POST | /api/employees/{employee_id}/reactivate | reactivate_employee | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9336 |
| POST | /api/employees/{employee_id}/upgrade | upgrade_employee | Bearer | — | EmployeeUpgrade: designation*, basic_salary*, effective_date, reason | JSON (untyped dict/list) | backend/server.py:11078 |
| GET | /api/employees/{employee_id}/upgrade-history | get_upgrade_history | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11052 |
| POST | /api/employees/{employee_id}/upload | upload_employee_file | Bearer | — | Body_upload_employee_file_api_employees__employee_id__upload_post: file*, document_type | JSON (untyped dict/list) | backend/server.py:9363 |
| POST | /api/employees/{employee_id}/upload-bulk | upload_employee_files_bulk | Bearer | — | Body_upload_employee_files_bulk_api_employees__employee_id__upload_bulk_post: files*, document_type | JSON (untyped dict/list) | backend/server.py:9447 |

## `/api/employment-agreements` (8)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/employment-agreements | list_employment_agreements | Bearer | employee_id, status | — | JSON (untyped dict/list) | backend/server.py:21714 |
| POST | /api/employment-agreements | create_employment_agreement | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:21798 |
| GET | /api/employment-agreements/auto-populate | auto_populate_agreement_new | Bearer | employee_id | — | JSON (untyped dict/list) | backend/server.py:21736 |
| GET | /api/employment-agreements/{agreement_id} | get_employment_agreement | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:21783 |
| PUT | /api/employment-agreements/{agreement_id} | update_employment_agreement | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:21875 |
| DELETE | /api/employment-agreements/{agreement_id} | delete_employment_agreement | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:21905 |
| GET | /api/employment-agreements/{agreement_id}/auto-populate | auto_populate_agreement | Bearer | employee_id | — | JSON (untyped dict/list) | backend/server.py:21960 |
| POST | /api/employment-agreements/{agreement_id}/sign | sign_agreement | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:21919 |

## `/api/employment-applications` (9)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/employment-applications | list_employment_applications | Bearer | status | — | JSON (untyped dict/list) | backend/server.py:22013 |
| POST | /api/employment-applications | create_employment_application | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:22032 |
| GET | /api/employment-applications/{application_id} | get_employment_application | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:22054 |
| PUT | /api/employment-applications/{application_id} | update_employment_application | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:22072 (+1 defs) |
| DELETE | /api/employment-applications/{application_id} | delete_employment_application | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:22247 |
| POST | /api/employment-applications/{application_id}/convert-to-employee | convert_application_to_employee | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:22180 |
| GET | /api/employment-applications/{application_id}/documents | get_application_documents | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:22332 |
| PUT | /api/employment-applications/{application_id}/status | update_application_status | Bearer | status*, notes | — | JSON (untyped dict/list) | backend/server.py:22150 |
| POST | /api/employment-applications/{application_id}/upload | upload_application_document | Bearer | — | Body_upload_application_document_api_employment_applications__application_id__upload_post: file*, document_type | JSON (untyped dict/list) | backend/server.py:22269 |

## `/api/error-autofix` (15)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/error-autofix/config | get_error_autofix_config | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24442 |
| POST | /api/error-autofix/config | update_error_autofix_config | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:24458 |
| GET | /api/error-autofix/dashboard | get_error_autofix_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24425 |
| GET | /api/error-autofix/errors | get_detected_errors | Bearer | category, status, limit | — | JSON (untyped dict/list) | backend/server.py:24475 (+1 defs) |
| DELETE | /api/error-autofix/errors | clear_all_errors | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24593 |
| DELETE | /api/error-autofix/errors/{error_id} | resolve_error | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24570 |
| POST | /api/error-autofix/errors/{error_id}/generate-fix | generate_error_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24494 |
| GET | /api/error-autofix/fixes | get_error_fixes | Bearer | error_id, status | — | JSON (untyped dict/list) | backend/server.py:24520 |
| POST | /api/error-autofix/fixes/{fix_id}/apply | apply_error_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24537 (+1 defs) |
| POST | /api/error-autofix/fixes/{fix_id}/rollback | rollback_error_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24554 |
| POST | /api/error-autofix/report | report_error | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:24611 (+2 defs) |
| POST | /api/error-autofix/scan-all | scan_all_errors | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24690 |
| POST | /api/error-autofix/scan-api | scan_and_fix | Bearer | — | — | JSON (untyped dict/list) | unknown |
| POST | /api/error-autofix/scan-frontend | scan_and_fix_frontend | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24639 |
| POST | /api/error-autofix/scan-login | scan_and_fix_login_errors | Bearer | — | — | JSON (untyped dict/list) | backend/error_autofix_agent.py:990 (+1 defs) |

## `/api/error-fix-52` (12)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| DELETE | /api/error-fix-52/clear | clear_errors_52 | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25920 |
| GET | /api/error-fix-52/dashboard | get_error_fix_52_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25828 |
| GET | /api/error-fix-52/errors | get_error_fix_52_errors | Bearer | status, category, limit | — | JSON (untyped dict/list) | backend/server.py:25839 |
| POST | /api/error-fix-52/fix/{error_id} | fix_specific_error_52 | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25888 |
| GET | /api/error-fix-52/patterns | get_learned_patterns | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:25931 (+2 defs) |
| DELETE | /api/error-fix-52/patterns | clear_learned_patterns | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25944 |
| POST | /api/error-fix-52/report | report_error_to_52_agent | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25865 |
| POST | /api/error-fix-52/scan | scan_for_errors_52 | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25877 |
| POST | /api/error-fix-52/start-monitoring | start_error_monitoring_52 | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25899 |
| POST | /api/error-fix-52/stop-monitoring | stop_error_monitoring_52 | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25910 |
| POST | /api/error-fix-52/teach-pattern | teach_error_pattern | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25954 |
| GET | /api/error-fix-52/types | get_error_fix_52_types | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25855 |

## `/api/errors` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/errors/report | report_frontend_error | Bearer | — | FrontendErrorReport: message*, stack_trace, url, user_agent, component, additional_context | JSON (untyped dict/list) | backend/server.py:29083 |

## `/api/exchange-rates` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/exchange-rates | get_exchange_rates | None declared | — | — | JSON (untyped dict/list) | backend/server.py:387 (+1 defs) |
| POST | /api/exchange-rates/refresh | refresh_exchange_rates | None declared | — | — | JSON (untyped dict/list) | backend/server.py:469 |

## `/api/expenses` (10)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/expenses | list_expenses | Bearer | store_id, category, expense_type, start_date, end_date, status, skip, limit | — | JSON (untyped dict/list) | backend/server.py:33582 |
| POST | /api/expenses | create_expense | Bearer | — | ExpenseCreate: title*, amount*, category*, expense_type, store_id, date*, description, payment_method, reference_number, is_recurring, recurring_day, vendor_name … | JSON (untyped dict/list) | backend/server.py:33795 |
| GET | /api/expenses/budgets | get_expense_budgets | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:33925 |
| PUT | /api/expenses/budgets/{category} | update_expense_budget | Bearer | monthly_budget*, alert_threshold | — | JSON (untyped dict/list) | backend/server.py:33948 |
| GET | /api/expenses/categories | get_expense_categories | None declared | — | — | JSON (untyped dict/list) | backend/server.py:33632 |
| GET | /api/expenses/summary | get_expense_summary | Bearer | store_id, period, start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:33638 |
| GET | /api/expenses/trends | get_expense_trends | Bearer | store_id, months | — | JSON (untyped dict/list) | backend/server.py:33743 |
| GET | /api/expenses/{expense_id} | get_expense | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:33847 |
| PUT | /api/expenses/{expense_id} | update_expense | Bearer | — | ExpenseUpdate: title, amount, category, expense_type, store_id, date, description, payment_method, reference_number, is_recurring, recurring_day, vendor_name … | JSON (untyped dict/list) | backend/server.py:33863 |
| DELETE | /api/expenses/{expense_id} | delete_expense | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:33896 |

## `/api/export-download` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/export-download/{filename} | export_download | None declared | token | — | JSON (untyped dict/list) | backend/server.py:41662 |

## `/api/fabrics` (10)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/fabrics | list_fabrics | Bearer | category, suitable_for, search, limit, skip | — | JSON (untyped dict/list) | backend/server.py:38886 |
| POST | /api/fabrics | create_fabric | Bearer | — | FabricCreate: name*, category*, description, color, pattern, price_per_meter, available_quantity, image_url, suitable_for, care_instructions, composition | JSON (untyped dict/list) | backend/server.py:38917 |
| GET | /api/fabrics/categories | get_fabric_categories | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:38880 |
| POST | /api/fabrics/custom-stitch-request | create_custom_stitch_request | Bearer | — | CustomStitchRequest: fabric_id*, clothing_type*, measurements*, design_notes, quantity, urgency, customer_name*, customer_phone*, customer_email, delivery_address | JSON (untyped dict/list) | backend/server.py:39016 |
| GET | /api/fabrics/custom-stitch-requests | list_custom_stitch_requests | Bearer | status | — | JSON (untyped dict/list) | backend/server.py:39060 |
| PUT | /api/fabrics/custom-stitch-requests/{request_id}/status | update_stitch_request_status | Bearer | — | Body_update_stitch_request_status_api_fabrics_custom_stitch_requests__request_id__status_put: status*, notes | JSON (untyped dict/list) | backend/server.py:39081 |
| POST | /api/fabrics/upload-image | upload_fabric_image | Bearer | — | Body_upload_fabric_image_api_fabrics_upload_image_post: file* | JSON (untyped dict/list) | backend/server.py:38975 |
| PUT | /api/fabrics/{fabric_id} | update_fabric | Bearer | — | FabricCreate: name*, category*, description, color, pattern, price_per_meter, available_quantity, image_url, suitable_for, care_instructions, composition | JSON (untyped dict/list) | backend/server.py:38937 |
| DELETE | /api/fabrics/{fabric_id} | delete_fabric | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:38959 |
| GET | /api/fabrics/{fabric_id} | get_fabric | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:39119 |

## `/api/face-attendance` (8)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/face-attendance/mark | mark_face_attendance | Bearer | — | FaceAttendanceRequest: employee_id*, store_id*, image* | JSON (untyped dict/list) | backend/server.py:10231 (+2 defs) |
| GET | /api/face-attendance/models | get_face_models | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:10187 |
| POST | /api/face-attendance/models/change | change_face_model | Bearer | — | FaceModelChangeRequest: model* | JSON (untyped dict/list) | backend/server.py:10197 |
| POST | /api/face-attendance/register | register_face | Bearer | — | FaceRegistrationRequest: employee_id*, image* | JSON (untyped dict/list) | backend/server.py:10203 (+2 defs) |
| DELETE | /api/face-attendance/registration/{employee_id} | delete_face_registration | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:10270 |
| GET | /api/face-attendance/registrations | get_all_face_registrations | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:10261 |
| GET | /api/face-attendance/status/{employee_id} | get_face_registration_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:10249 |
| POST | /api/face-attendance/verify | verify_face | Bearer | — | FaceVerifyRequest: image* | JSON (untyped dict/list) | backend/server.py:10219 (+2 defs) |

## `/api/global-search` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/global-search | global_search | Bearer | q | — | JSON (untyped dict/list) | backend/server.py:5694 |

## `/api/gmb` (7)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/gmb/auth-url/{store_id} | get_gmb_auth_url | Bearer | redirect_uri* | — | JSON (untyped dict/list) | backend/server.py:22569 |
| POST | /api/gmb/callback | gmb_oauth_callback | Bearer | — | Body_gmb_oauth_callback_api_gmb_callback_post: code*, state*, redirect_uri* | JSON (untyped dict/list) | backend/server.py:22623 |
| GET | /api/gmb/connection/{store_id} | get_gmb_connection | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:22734 |
| DELETE | /api/gmb/connection/{store_id} | disconnect_gmb | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:22762 |
| GET | /api/gmb/insights/{store_id} | get_gmb_insights | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:22938 |
| GET | /api/gmb/reviews/{store_id} | get_gmb_reviews | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:22816 |
| POST | /api/gmb/reviews/{store_id}/reply | post_gmb_review_reply | Bearer | — | Body_post_gmb_review_reply_api_gmb_reviews__store_id__reply_post: review_id*, location_name*, reply_text* | JSON (untyped dict/list) | backend/server.py:22895 |

## `/api/gst-automation` (12)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/gst-automation/calculate | calculate_gst | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:25991 (+1 defs) |
| GET | /api/gst-automation/dashboard | get_gst_automation_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25968 |
| POST | /api/gst-automation/e-invoice/batch | generate_e_invoices_batch | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:26156 (+1 defs) |
| POST | /api/gst-automation/e-invoice/generate | generate_e_invoice | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:26135 (+1 defs) |
| GET | /api/gst-automation/e-invoice/stats | get_e_invoice_stats | Bearer | gstin* | — | JSON (untyped dict/list) | backend/server.py:26179 (+1 defs) |
| POST | /api/gst-automation/invoice | create_gst_invoice | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:26009 (+1 defs) |
| POST | /api/gst-automation/itc/record | record_itc | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:26088 (+1 defs) |
| GET | /api/gst-automation/itc/summary | get_itc_summary | Bearer | period | — | JSON (untyped dict/list) | backend/server.py:26106 (+1 defs) |
| GET | /api/gst-automation/returns | get_gst_returns | Bearer | gstin*, return_type | — | JSON (untyped dict/list) | backend/server.py:26075 |
| POST | /api/gst-automation/returns/gstr1/generate | generate_gstr1 | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:26029 (+1 defs) |
| POST | /api/gst-automation/returns/gstr3b/generate | generate_gstr3b | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:26052 (+1 defs) |
| GET | /api/gst-automation/summary | get_gst_summary | Bearer | gstin*, from_date*, to_date* | — | JSON (untyped dict/list) | backend/server.py:11451 (+3 defs) |

## `/api/gst-config` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/gst-config | get_gst_config | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11193 |
| PUT | /api/gst-config | update_gst_config | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11224 |

## `/api/gst-ledger` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/gst-ledger | get_gst_ledger | Bearer | entry_type, from_date, to_date, reference_type, party_gstin, limit | — | JSON (untyped dict/list) | backend/server.py:11717 |
| GET | /api/gst-ledger/by-slab | get_gst_by_slab | Bearer | from_date, to_date | — | JSON (untyped dict/list) | backend/server.py:11796 |
| GET | /api/gst-ledger/summary | get_gst_summary | Bearer | from_date, to_date | — | JSON (untyped dict/list) | backend/server.py:11451 (+3 defs) |

## `/api/gst-reports` (8)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/gst-reports/eway-bills | get_eway_bills | Bearer | from_date*, to_date* | — | JSON (untyped dict/list) | backend/server.py:41236 |
| POST | /api/gst-reports/eway-bills | create_eway_bill | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:41347 |
| GET | /api/gst-reports/export/gstr1-json | export_gstr1_json | Bearer | from_date, to_date, gstin | — | JSON (untyped dict/list) | backend/server.py:40857 |
| GET | /api/gst-reports/export/gstr3b-json | export_gstr3b_json | Bearer | from_date*, to_date* | — | JSON (untyped dict/list) | backend/server.py:40952 |
| GET | /api/gst-reports/gstr1 | get_gstr1_report | Bearer | from_date, to_date | — | JSON (untyped dict/list) | backend/server.py:40392 (+1 defs) |
| GET | /api/gst-reports/gstr2 | get_gstr2_report | Bearer | from_date*, to_date* | — | JSON (untyped dict/list) | backend/server.py:41102 |
| GET | /api/gst-reports/gstr3b | get_gstr3b_report | Bearer | from_date, to_date | — | JSON (untyped dict/list) | backend/server.py:40556 (+1 defs) |
| GET | /api/gst-reports/hsn-summary | get_hsn_summary_report | Bearer | from_date, to_date | — | JSON (untyped dict/list) | backend/server.py:40767 |

## `/api/gst-slabs` (6)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/gst-slabs | list_gst_slabs | Bearer | active_only | — | JSON (untyped dict/list) | backend/server.py:11503 |
| POST | /api/gst-slabs | create_gst_slab | Bearer | — | GSTSlabCreate: code*, name*, total_rate*, cgst_rate*, sgst_rate*, igst_rate*, cess_rate, description, is_active, effective_from | JSON (untyped dict/list) | backend/server.py:11524 |
| POST | /api/gst-slabs/initialize | initialize_default_gst_slabs | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11588 |
| GET | /api/gst-slabs/{slab_id} | get_gst_slab | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11514 |
| PUT | /api/gst-slabs/{slab_id} | update_gst_slab | Bearer | — | GSTSlabUpdate: name, description, is_active, cess_rate | JSON (untyped dict/list) | backend/server.py:11546 |
| DELETE | /api/gst-slabs/{slab_id} | delete_gst_slab | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11569 |

## `/api/gst-summary` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/gst-summary | get_gst_summary | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:11451 (+3 defs) |

## `/api/gst` (6)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/gst/lookup/{gstin} | lookup_gstin | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:8907 |
| GET | /api/gst/reports/gstr1 | get_gstr1_report | Bearer | start_date*, end_date* | — | JSON (untyped dict/list) | backend/server.py:40392 (+1 defs) |
| GET | /api/gst/reports/gstr3b | get_gstr3b_report | Bearer | month*, year* | — | JSON (untyped dict/list) | backend/server.py:40556 (+1 defs) |
| GET | /api/gst/reports/hsn-summary | get_hsn_summary | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/routes/gst_reports.py:180 |
| GET | /api/gst/reports/reconciliation | get_gst_reconciliation | Bearer | month*, year* | — | JSON (untyped dict/list) | backend/routes/gst_reports.py:240 |
| POST | /api/gst/verify | verify_gstin | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:9065 |

## `/api/health` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/health | health_check | None declared | — | — | JSON (untyped dict/list) | backend/enhanced_agents.py:404 (+1 defs) |

## `/api/hsn-codes` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/hsn-codes | list_hsn_codes | Bearer | search, gst_slab_id | — | JSON (untyped dict/list) | backend/server.py:11627 |
| POST | /api/hsn-codes | create_hsn_code | Bearer | — | HSNCodeCreate: code*, description*, gst_slab_id*, category, is_active | JSON (untyped dict/list) | backend/server.py:11655 |
| PUT | /api/hsn-codes/{hsn_id} | update_hsn_code | Bearer | — | HSNCodeCreate: code*, description*, gst_slab_id*, category, is_active | JSON (untyped dict/list) | backend/server.py:11681 |
| DELETE | /api/hsn-codes/{hsn_id} | delete_hsn_code | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:11706 |

## `/api/inventory` (18)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/inventory | list_inventory | Bearer | store_id, item_id | — | JSON (untyped dict/list) | backend/server.py:6789 (+1 defs) |
| POST | /api/inventory/adjust | adjust_inventory | Bearer | variant_id*, store_id*, quantity*, purchase_rate | — | JSON (untyped dict/list) | backend/server.py:7093 |
| GET | /api/inventory/alerts | get_inventory_alerts | Bearer | status, skip, limit | — | JSON (untyped dict/list) | backend/server.py:39684 |
| POST | /api/inventory/alerts/check | check_and_create_alerts | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:39723 |
| GET | /api/inventory/alerts/settings | get_inventory_alert_settings | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:39638 |
| PUT | /api/inventory/alerts/settings | update_inventory_alert_settings | Bearer | — | InventoryAlertSettings: enabled, low_stock_threshold, out_of_stock_alert, channels, email_recipients, phone_recipients | JSON (untyped dict/list) | backend/server.py:39662 |
| POST | /api/inventory/central/add | add_stock_endpoint | Bearer | — | Body_add_stock_endpoint_api_inventory_central_add_post: variant_id*, quantity*, item_id, warehouse_id, reference_id, reference_type, notes | JSON (untyped dict/list) | backend/server.py:28452 |
| POST | /api/inventory/central/adjust | adjust_central_stock | Bearer | — | Body_adjust_central_stock_api_inventory_central_adjust_post: variant_id*, new_quantity*, reason*, item_id, warehouse_id | JSON (untyped dict/list) | backend/server.py:28405 |
| GET | /api/inventory/central/all | get_all_central_stock | Bearer | warehouse_id, low_stock_only | — | JSON (untyped dict/list) | backend/server.py:28358 |
| POST | /api/inventory/central/check-availability | check_stock_availability | Bearer | warehouse_id | array | JSON (untyped dict/list) | backend/server.py:28391 (+1 defs) |
| POST | /api/inventory/central/deduct | deduct_stock_endpoint | Bearer | — | Body_deduct_stock_endpoint_api_inventory_central_deduct_post: variant_id*, quantity*, item_id, warehouse_id, reference_id, reference_type, notes, allow_negative | JSON (untyped dict/list) | backend/server.py:28488 |
| POST | /api/inventory/central/migrate | migrate_stock_data | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:28614 |
| GET | /api/inventory/central/movements | get_stock_movements_endpoint | Bearer | variant_id, item_id, movement_type, from_date, to_date, limit | — | JSON (untyped dict/list) | backend/server.py:28559 |
| GET | /api/inventory/central/stock | get_central_stock | Bearer | variant_id, item_id, warehouse_id | — | JSON (untyped dict/list) | backend/server.py:28335 |
| GET | /api/inventory/central/summary | get_stock_summary_endpoint | Bearer | warehouse_id | — | JSON (untyped dict/list) | backend/server.py:28601 |
| POST | /api/inventory/central/transfer | transfer_stock_endpoint | Bearer | — | Body_transfer_stock_endpoint_api_inventory_central_transfer_post: variant_id*, quantity*, from_warehouse_id*, to_warehouse_id*, item_id, notes | JSON (untyped dict/list) | backend/server.py:28526 |
| POST | /api/inventory/sync-items | sync_inventory_items | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:6900 |
| DELETE | /api/inventory/{inventory_id} | delete_inventory | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7198 |

## `/api/invoice-settings` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/invoice-settings | get_invoice_settings | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:19829 |
| PUT | /api/invoice-settings | update_invoice_settings | Bearer | — | InvoiceSettingsUpdate: invoice_title, company_name, company_address, company_phone, company_email, company_website, company_logo, gstin, pan, invoice_prefix, invoice_starting_number, quotation_prefix … | JSON (untyped dict/list) | backend/server.py:19886 |
| GET | /api/invoice-settings/next-number | get_next_invoice_number | Bearer | doc_type | — | JSON (untyped dict/list) | backend/server.py:19909 |

## `/api/invoices` (8)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/invoices | list_invoices | Bearer | status, customer_id, date_from, date_to | — | JSON (untyped dict/list) | backend/server.py:12299 |
| POST | /api/invoices | create_invoice | Bearer | — | InvoiceCreate: order_id, customer_id, customer_name, customer_phone, customer_email, customer_address, customer_gst, customer_state, items, line_items, subtotal, discount_amount … | JSON (untyped dict/list) | backend/server.py:12321 |
| GET | /api/invoices/{invoice_id} | get_invoice | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12540 |
| PUT | /api/invoices/{invoice_id} | update_invoice | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:12587 |
| DELETE | /api/invoices/{invoice_id} | delete_invoice | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12604 |
| POST | /api/invoices/{invoice_id}/payment | add_invoice_payment | Bearer | method*, amount* | — | JSON (untyped dict/list) | backend/server.py:12547 |
| POST | /api/invoices/{invoice_id}/payments | record_invoice_payment | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:12680 |
| PUT | /api/invoices/{invoice_id}/status | update_invoice_status | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:12653 |

## `/api/item-discounts` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/item-discounts | list_item_discounts | Bearer | item_id, category_id, active_only | — | JSON (untyped dict/list) | backend/server.py:12894 |
| POST | /api/item-discounts | create_item_discount | Bearer | — | ItemDiscountCreate: name, item_id, variant_id, category_id, brand_id, discount_type, discount_value, min_quantity, valid_from*, valid_until*, description, active … | JSON (untyped dict/list) | backend/server.py:12917 |
| GET | /api/item-discounts/calculate | calculate_item_discount | Bearer | item_id, variant_id, category_id, brand_id, quantity, original_price, store_id, apply_on | — | JSON (untyped dict/list) | backend/server.py:12944 |
| PUT | /api/item-discounts/{discount_id} | update_item_discount | Bearer | — | ItemDiscountCreate: name, item_id, variant_id, category_id, brand_id, discount_type, discount_value, min_quantity, valid_from*, valid_until*, description, active … | JSON (untyped dict/list) | backend/server.py:12931 |
| DELETE | /api/item-discounts/{discount_id} | delete_item_discount | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12939 |

## `/api/items` (9)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/items | list_items | Bearer | search, category_id, brand_id, active | — | JSON (untyped dict/list) | backend/server.py:6091 (+1 defs) |
| POST | /api/items | create_item | Bearer | — | ItemCreate: name*, sku, category_id, brand_id, style_code, description, hsn_code, gst_slab_id, gst_rate, gst_inclusive, mrp, selling_price … | JSON (untyped dict/list) | backend/server.py:6218 |
| POST | /api/items/import | import_items | Bearer | — | Body_import_items_api_items_import_post: file* | JSON (untyped dict/list) | backend/server.py:6383 |
| POST | /api/items/import/preview | preview_items_import | Bearer | — | Body_preview_items_import_api_items_import_preview_post: file* | JSON (untyped dict/list) | backend/server.py:6323 |
| GET | /api/items/{item_id} | get_item | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:6206 |
| PUT | /api/items/{item_id} | update_item | Bearer | — | ItemCreate: name*, sku, category_id, brand_id, style_code, description, hsn_code, gst_slab_id, gst_rate, gst_inclusive, mrp, selling_price … | JSON (untyped dict/list) | backend/server.py:6609 |
| DELETE | /api/items/{item_id} | delete_item | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:6618 |
| POST | /api/items/{item_id}/default-variant | ensure_default_variant | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:6721 |
| POST | /api/items/{item_id}/generate-ai-images | trigger_ai_image_generation | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:6590 |

## `/api/leaves` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/leaves | list_leaves | Bearer | employee_id, status, leave_type | — | JSON (untyped dict/list) | backend/routes/hr.py:122 |
| POST | /api/leaves | create_leave_request | Bearer | — | — | JSON (untyped dict/list) | backend/routes/hr.py:145 |
| DELETE | /api/leaves/{leave_id} | delete_leave | Bearer | — | — | JSON (untyped dict/list) | backend/routes/hr.py:220 |
| PUT | /api/leaves/{leave_id}/approve | approve_leave | Bearer | — | — | JSON (untyped dict/list) | backend/routes/hr.py:172 |
| PUT | /api/leaves/{leave_id}/reject | reject_leave | Bearer | — | — | JSON (untyped dict/list) | backend/routes/hr.py:193 |

## `/api/ledger-management` (11)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/ledger-management/groups | get_ledger_groups | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:35810 |
| POST | /api/ledger-management/groups | create_ledger_group | Bearer | — | LedgerGroupCreate: name*, parent_group_id*, type, nature, affects_gross_profit, description | JSON (untyped dict/list) | backend/server.py:35851 |
| PUT | /api/ledger-management/groups/{group_id} | update_ledger_group | Bearer | — | LedgerGroupCreate: name*, parent_group_id*, type, nature, affects_gross_profit, description | JSON (untyped dict/list) | backend/server.py:35902 |
| DELETE | /api/ledger-management/groups/{group_id} | delete_ledger_group | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:35933 |
| GET | /api/ledger-management/ledgers | get_ledgers | Bearer | group_id, search, ledger_type, active_only, limit | — | JSON (untyped dict/list) | backend/server.py:35963 |
| POST | /api/ledger-management/ledgers | create_ledger | Bearer | — | LedgerCreate: name*, group_id*, opening_balance, opening_balance_type, contact_person, address, city, state, pincode, country, phone, email … | JSON (untyped dict/list) | backend/server.py:36059 |
| GET | /api/ledger-management/ledgers/{ledger_id} | get_ledger_detail | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:36018 |
| PUT | /api/ledger-management/ledgers/{ledger_id} | update_ledger | Bearer | — | LedgerCreate: name*, group_id*, opening_balance, opening_balance_type, contact_person, address, city, state, pincode, country, phone, email … | JSON (untyped dict/list) | backend/server.py:36133 |
| DELETE | /api/ledger-management/ledgers/{ledger_id} | delete_ledger | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:36192 |
| POST | /api/ledger-management/ledgers/{ledger_id}/transaction | add_ledger_transaction | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:36217 |
| GET | /api/ledger-management/summary | get_ledger_summary | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:36261 |

## `/api/ledger` (19)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/ledger/entries | create_ledger_entry | None declared | db | Body_create_ledger_entry_api_ledger_entries_post: entry*, current_user | JSON (untyped dict/list) | backend/server.py:38306 (+1 defs) |
| GET | /api/ledger/entries | get_ledger_entries | None declared | page, limit, start_date, end_date, ledger_head_id, payment_mode, entry_type, status, search, db | object | JSON (untyped dict/list) | backend/server.py:38406 (+1 defs) |
| GET | /api/ledger/entries/{entry_id} | get_ledger_entry | None declared | db | object | JSON (untyped dict/list) | backend/server.py:38471 (+1 defs) |
| PUT | /api/ledger/entries/{entry_id} | update_ledger_entry | None declared | db | Body_update_ledger_entry_api_ledger_entries__entry_id__put: update*, current_user | JSON (untyped dict/list) | backend/server.py:38482 (+1 defs) |
| DELETE | /api/ledger/entries/{entry_id} | delete_ledger_entry | None declared | db | object | JSON (untyped dict/list) | backend/server.py:38525 (+1 defs) |
| PUT | /api/ledger/entries/{entry_id}/approve | approve_entry | None declared | db | object | JSON (untyped dict/list) | backend/routes/ledger.py:940 |
| PUT | /api/ledger/entries/{entry_id}/reject | reject_entry | None declared | reason*, db | object | JSON (untyped dict/list) | backend/routes/ledger.py:975 |
| GET | /api/ledger/export/excel | export_to_excel | None declared | start_date*, end_date*, db | object | JSON (untyped dict/list) | backend/routes/ledger.py:854 |
| GET | /api/ledger/export/pdf | export_to_pdf | None declared | start_date*, end_date*, report_type, db | object | JSON (untyped dict/list) | backend/routes/ledger.py:880 |
| POST | /api/ledger/heads | create_ledger_head | None declared | db | Body_create_ledger_head_api_ledger_heads_post: head*, current_user | JSON (untyped dict/list) | backend/server.py:38242 (+1 defs) |
| GET | /api/ledger/heads | get_ledger_heads | None declared | head_type, is_active, db | object | JSON (untyped dict/list) | backend/server.py:38272 (+1 defs) |
| PUT | /api/ledger/heads/{head_id} | update_ledger_head | None declared | db | Body_update_ledger_head_api_ledger_heads__head_id__put: head*, current_user | JSON (untyped dict/list) | backend/server.py:38288 (+1 defs) |
| GET | /api/ledger/pending-approvals | get_pending_approvals | None declared | db | object | JSON (untyped dict/list) | backend/routes/ledger.py:916 |
| GET | /api/ledger/reports/bank-book | get_bank_book | None declared | start_date*, end_date*, db | object | JSON (untyped dict/list) | backend/server.py:36940 (+2 defs) |
| GET | /api/ledger/reports/cash-book | get_cash_book | None declared | start_date*, end_date*, db | object | JSON (untyped dict/list) | backend/server.py:36831 (+2 defs) |
| GET | /api/ledger/reports/day-wise | get_day_wise_summary | None declared | start_date*, end_date*, db | object | JSON (untyped dict/list) | backend/server.py:38644 (+1 defs) |
| GET | /api/ledger/reports/summary | get_monthly_summary | None declared | year*, month*, db | object | JSON (untyped dict/list) | backend/routes/ledger.py:660 |
| GET | /api/ledger/settings | get_ledger_settings | None declared | db | object | JSON (untyped dict/list) | backend/server.py:38547 (+1 defs) |
| PUT | /api/ledger/settings/opening-balance | update_opening_balance | None declared | db | Body_update_opening_balance_api_ledger_settings_opening_balance_put: data*, current_user | JSON (untyped dict/list) | backend/server.py:38553 (+1 defs) |

## `/api/loans` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/loans | list_loans | Bearer | employee_id, status | — | JSON (untyped dict/list) | backend/server.py:10802 |
| PUT | /api/loans/{loan_id}/approve | approve_loan | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:10950 |
| PUT | /api/loans/{loan_id}/reject | reject_loan | Bearer | reason | — | JSON (untyped dict/list) | backend/server.py:10974 |
| POST | /api/loans/{loan_id}/repayment | record_loan_repayment | Bearer | — | LoanRepayment: amount*, notes | JSON (untyped dict/list) | backend/server.py:10998 |

## `/api/loyalty` (7)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/loyalty/customer/{customer_id} | get_customer_loyalty | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12734 (+1 defs) |
| POST | /api/loyalty/earn | earn_loyalty_points | Bearer | — | LoyaltyTransactionCreate: customer_id*, type*, points*, sale_id, description | JSON (untyped dict/list) | backend/server.py:19373 |
| GET | /api/loyalty/leaderboard | get_loyalty_leaderboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:19478 |
| POST | /api/loyalty/redeem | redeem_loyalty_points | Bearer | — | LoyaltyTransactionCreate: customer_id*, type*, points*, sale_id, description | JSON (untyped dict/list) | backend/server.py:19427 |
| GET | /api/loyalty/scan/{qr_data} | scan_loyalty_card | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:8119 |
| GET | /api/loyalty/settings | get_loyalty_settings | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:19296 |
| PUT | /api/loyalty/settings | update_loyalty_settings | Bearer | — | LoyaltySettingsUpdate: points_per_rupee, point_value, min_redeem_points, max_redeem_percent, point_expiry_days, tiers, is_active | JSON (untyped dict/list) | backend/server.py:19320 |

## `/api/monitoring` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/monitoring/health | get_monitoring_health | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26424 |
| GET | /api/monitoring/snapshots | get_monitoring_snapshots | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:26437 |
| POST | /api/monitoring/start | start_monitoring | Bearer | — | — | JSON (untyped dict/list) | backend/runtime_autofix_agent.py:631 (+8 defs) |
| POST | /api/monitoring/stop | stop_monitoring | Bearer | — | — | JSON (untyped dict/list) | backend/runtime_autofix_agent.py:647 (+8 defs) |

## `/api/notifications` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/notifications/subscribe | subscribe_push_notifications | Bearer | — | PushSubscription: subscription*, user_id*, tenant_id* | JSON (untyped dict/list) | backend/server.py:18402 |
| POST | /api/notifications/unsubscribe | unsubscribe_push_notifications | Bearer | user_id | — | JSON (untyped dict/list) | backend/server.py:18416 |

## `/api/orchestrator` (25)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/orchestrator/analytics | get_routing_analytics | Bearer | hours | — | JSON (untyped dict/list) | backend/server.py:25198 (+1 defs) |
| GET | /api/orchestrator/analytics/by-agent | get_error_analytics_by_agent | Bearer | hours | — | JSON (untyped dict/list) | backend/server.py:25414 |
| GET | /api/orchestrator/analytics/by-category | get_error_analytics_by_category | Bearer | hours | — | JSON (untyped dict/list) | backend/server.py:25378 |
| GET | /api/orchestrator/analytics/by-severity | get_error_analytics_by_severity | Bearer | hours | — | JSON (untyped dict/list) | backend/server.py:25360 |
| GET | /api/orchestrator/analytics/by-source | get_error_analytics_by_source | Bearer | hours | — | JSON (untyped dict/list) | backend/server.py:25396 |
| GET | /api/orchestrator/analytics/comprehensive | get_comprehensive_error_analytics | Bearer | hours | — | JSON (untyped dict/list) | backend/server.py:25342 |
| GET | /api/orchestrator/analytics/hourly-trend | get_hourly_error_trend | Bearer | hours | — | JSON (untyped dict/list) | backend/server.py:25432 (+1 defs) |
| POST | /api/orchestrator/communication/consult | request_agent_consultation | Bearer | — | Body_request_agent_consultation_api_orchestrator_communication_consult_post: error_id*, requesting_agent*, target_agent*, question* | JSON (untyped dict/list) | backend/server.py:25569 (+1 defs) |
| POST | /api/orchestrator/communication/handoff | trigger_error_handoff | Bearer | — | Body_trigger_error_handoff_api_orchestrator_communication_handoff_post: error_id*, from_agent*, to_agent*, reason | JSON (untyped dict/list) | backend/server.py:25528 |
| GET | /api/orchestrator/communication/log | get_agent_communication_log | Bearer | limit, error_id, agent_id, message_type, hours | — | JSON (untyped dict/list) | backend/server.py:25452 |
| POST | /api/orchestrator/communication/send | send_agent_message | Bearer | — | Body_send_agent_message_api_orchestrator_communication_send_post: from_agent*, to_agent*, message_type*, content*, error_id, priority | JSON (untyped dict/list) | backend/server.py:25498 |
| GET | /api/orchestrator/communication/stats | get_agent_communication_stats | Bearer | hours | — | JSON (untyped dict/list) | backend/server.py:25480 (+1 defs) |
| GET | /api/orchestrator/error-timeline | get_error_timeline_endpoint | Bearer | hours | — | JSON (untyped dict/list) | backend/server.py:25322 |
| GET | /api/orchestrator/live-errors | get_live_errors_feed | Bearer | limit, status, severity, since_minutes | — | JSON (untyped dict/list) | backend/server.py:25218 |
| GET | /api/orchestrator/live-errors/{error_id} | get_error_details | Bearer | — | — | JSON (untyped dict/list) | backend/runtime_autofix_agent.py:606 (+1 defs) |
| PUT | /api/orchestrator/live-errors/{error_id}/acknowledge | acknowledge_error_endpoint | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25288 |
| PUT | /api/orchestrator/live-errors/{error_id}/resolve | resolve_error_endpoint | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:25303 |
| GET | /api/orchestrator/notifications | get_orchestrator_notifications | Bearer | limit, unread_only | — | JSON (untyped dict/list) | backend/server.py:25152 |
| DELETE | /api/orchestrator/notifications/{notification_id} | dismiss_notification | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25184 (+1 defs) |
| PUT | /api/orchestrator/notifications/{notification_id}/read | mark_notification_read | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25170 (+3 defs) |
| POST | /api/orchestrator/report-error | report_error_endpoint | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:25240 |
| POST | /api/orchestrator/route-error | route_error_to_agent | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:25128 |
| POST | /api/orchestrator/start-all | start_all_agents_endpoint | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25098 |
| GET | /api/orchestrator/status | get_orchestrator_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25083 |
| POST | /api/orchestrator/stop-all | stop_all_agents_endpoint | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25113 |

## `/api/orders` (7)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/orders/checkout | create_checkout_order | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:17532 |
| GET | /api/orders/online | get_online_orders | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17637 |
| POST | /api/orders/online | create_online_order | Bearer | — | Body_create_online_order_api_orders_online_post: customer*, items*, total, subtotal, tax_amount, notes, delivery_date | JSON (untyped dict/list) | backend/server.py:17723 |
| GET | /api/orders/online/{order_id} | get_online_order | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17647 |
| PUT | /api/orders/online/{order_id} | update_online_order | Bearer | — | Body_update_online_order_api_orders_online__order_id__put: customer, notes, delivery_date | JSON (untyped dict/list) | backend/server.py:17656 |
| PUT | /api/orders/online/{order_id}/status | update_online_order_status | Bearer | — | Body_update_online_order_status_api_orders_online__order_id__status_put: status*, cancel_reason | JSON (untyped dict/list) | backend/server.py:17690 |
| POST | /api/orders/verify-payment | verify_payment | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:17585 |

## `/api/payroll` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/payroll | save_payroll_record | Bearer | — | PayrollRecord: employee_id*, month*, year*, total_salary*, daily_allowance, working_days, absent_days, gross_salary*, net_salary*, notes | JSON (untyped dict/list) | backend/server.py:10333 |
| GET | /api/payroll | list_payroll | Bearer | employee_id, month, year | — | JSON (untyped dict/list) | backend/server.py:10387 |
| POST | /api/payroll/generate | generate_payroll | Bearer | employee_id*, month*, year* | — | JSON (untyped dict/list) | backend/server.py:10687 |
| PUT | /api/payroll/{payroll_id}/status | update_payroll_status | Bearer | status* | — | JSON (untyped dict/list) | backend/server.py:10777 |

## `/api/performance` (11)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/performance/analyze | analyze_performance | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24817 (+1 defs) |
| GET | /api/performance/asset-analysis | analyze_assets | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24944 |
| POST | /api/performance/asset-compression | apply_asset_compression | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24961 (+1 defs) |
| POST | /api/performance/auto-optimize | auto_optimize_performance | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24910 |
| POST | /api/performance/code-splitting | apply_code_splitting | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24927 (+1 defs) |
| GET | /api/performance/dashboard | get_performance_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24793 |
| POST | /api/performance/full-optimization | run_full_optimization | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24978 (+1 defs) |
| GET | /api/performance/issues | get_performance_issues | Bearer | status, impact | — | JSON (untyped dict/list) | backend/server.py:24833 |
| POST | /api/performance/issues/{issue_id}/generate-optimization | generate_performance_optimization | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24850 |
| GET | /api/performance/optimizations | get_performance_optimizations | Bearer | status | — | JSON (untyped dict/list) | backend/server.py:24877 |
| POST | /api/performance/optimizations/{optimization_id}/apply | apply_performance_optimization | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24893 |

## `/api/permission-modules` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/permission-modules | get_permission_modules | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4289 |

## `/api/pos` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/pos/favorites | get_pos_favorites | Bearer | store_id, limit | — | JSON (untyped dict/list) | backend/server.py:16551 |
| POST | /api/pos/favorites | save_pos_favorites | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:16666 |
| DELETE | /api/pos/favorites | clear_pos_favorites | Bearer | store_id | — | JSON (untyped dict/list) | backend/server.py:16777 |
| POST | /api/pos/favorites/add | add_to_favorites | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:16696 |
| POST | /api/pos/favorites/remove | remove_from_favorites | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:16741 |

## `/api/posters` (14)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/posters | get_posters | Bearer | limit, campaign_type | — | JSON (untyped dict/list) | backend/poster_system.py:502 (+1 defs) |
| GET | /api/posters/analytics | get_poster_analytics | Bearer | — | — | JSON (untyped dict/list) | backend/poster_system.py:838 (+1 defs) |
| GET | /api/posters/business-info | get_business_info_for_posters | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32477 |
| POST | /api/posters/festivals | add_festival | Bearer | — | FestivalCreate: name*, date*, description, themes, colors | JSON (untyped dict/list) | backend/poster_system.py:121 (+1 defs) |
| GET | /api/posters/festivals | get_festivals | Bearer | upcoming_only | — | JSON (untyped dict/list) | backend/poster_system.py:147 (+1 defs) |
| POST | /api/posters/generate | generate_poster | Bearer | — | PosterCreate: title*, formats, campaign_type, product_ids, offer_text, festival_id, custom_message, include_logo, brand_colors, style | JSON (untyped dict/list) | backend/poster_system.py:184 (+1 defs) |
| POST | /api/posters/schedule | schedule | Bearer | — | ScheduledPost: poster_id*, platforms*, scheduled_time*, caption, hashtags | JSON (untyped dict/list) | unknown |
| GET | /api/posters/schedule | get_scheduled_posts | Bearer | status | — | JSON (untyped dict/list) | backend/poster_system.py:644 (+1 defs) |
| GET | /api/posters/social/accounts | get_connected_accounts | Bearer | — | — | JSON (untyped dict/list) | backend/poster_system.py:565 (+2 defs) |
| POST | /api/posters/social/connect | connect_social_account | Bearer | — | SocialAccountConnect: platform*, access_token*, page_id, account_id | JSON (untyped dict/list) | backend/poster_system.py:521 (+1 defs) |
| DELETE | /api/posters/social/{platform} | disconnect_social_account | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32570 |
| GET | /api/posters/{poster_id} | get_poster | Bearer | — | — | JSON (untyped dict/list) | backend/poster_system.py:482 (+1 defs) |
| GET | /api/posters/{poster_id}/image/{format} | get_poster_image | Bearer | — | — | JSON (untyped dict/list) | backend/poster_system.py:490 (+1 defs) |
| POST | /api/posters/{poster_id}/publish | publish_poster_now | Bearer | — | Body_publish_poster_now_api_posters__poster_id__publish_post: platforms*, caption, hashtags | JSON (untyped dict/list) | backend/server.py:32657 |

## `/api/print-templates` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/print-templates | list_print_templates | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17060 |
| GET | /api/print-templates/default | get_default_template | Bearer | template_type | — | JSON (untyped dict/list) | backend/server.py:17066 |

## `/api/printer` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/printer/print | print_to_network_printer | Bearer | — | PrinterRequest: ip*, port, data* | JSON (untyped dict/list) | backend/server.py:18151 |
| GET | /api/printer/test-connection | test_printer_connection | Bearer | ip*, port | — | JSON (untyped dict/list) | backend/server.py:18373 |
| POST | /api/printer/thermal-receipt | print_thermal_receipt | Bearer | — | ThermalReceiptRequest: printer_ip*, printer_port, invoice_number*, store_name*, store_address, store_phone, store_gstin, customer_name, customer_phone, items*, subtotal*, discount_amount … | JSON (untyped dict/list) | backend/server.py:18209 |

## `/api/public` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/public/catalogue | get_public_catalogue | None declared | tenant | — | JSON (untyped dict/list) | backend/server.py:5759 |
| POST | /api/public/checkout | public_checkout | None declared | — | server__CheckoutRequest__1: tenant_id*, customer_name*, customer_phone*, customer_email, shipping_address, items*, payment_method, notes | JSON (untyped dict/list) | backend/server.py:5956 |
| GET | /api/public/order/{order_id} | get_public_order | None declared | — | — | JSON (untyped dict/list) | backend/server.py:6026 |
| GET | /api/public/store-info | get_public_store_info | None declared | tenant | — | JSON (untyped dict/list) | backend/server.py:5866 |

## `/api/purchase-invoices` (11)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/purchase-invoices | list_purchase_invoices | Bearer | supplier_id, store_id, status | — | JSON (untyped dict/list) | backend/server.py:14258 |
| POST | /api/purchase-invoices | create_purchase_invoice | Bearer | — | PurchaseInvoiceCreate: supplier_id*, store_id*, invoice_number, invoice_date*, items*, subtotal*, tax_amount, discount_amount, freight_charges, other_charges, total_amount*, payment_status … | JSON (untyped dict/list) | backend/server.py:14298 |
| GET | /api/purchase-invoices/deleted | list_deleted_purchase_invoices | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:14278 |
| POST | /api/purchase-invoices/reprocess-accounting | reprocess_purchase_accounting | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:8817 |
| GET | /api/purchase-invoices/summary/stats | get_purchase_summary | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:13712 (+1 defs) |
| GET | /api/purchase-invoices/{invoice_id} | get_purchase_invoice | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:14291 |
| PUT | /api/purchase-invoices/{invoice_id} | update_purchase_invoice | Bearer | — | PurchaseInvoiceCreate: supplier_id*, store_id*, invoice_number, invoice_date*, items*, subtotal*, tax_amount, discount_amount, freight_charges, other_charges, total_amount*, payment_status … | JSON (untyped dict/list) | backend/server.py:14668 |
| DELETE | /api/purchase-invoices/{invoice_id} | delete_purchase_invoice | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:14698 |
| PUT | /api/purchase-invoices/{invoice_id}/payment | update_purchase_payment | Bearer | payment_status*, payment_method, amount_paid | — | JSON (untyped dict/list) | backend/server.py:14677 |
| DELETE | /api/purchase-invoices/{invoice_id}/permanent | permanently_delete_purchase_invoice | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:14773 |
| POST | /api/purchase-invoices/{invoice_id}/restore | restore_purchase_invoice | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:14745 |

## `/api/purchase-orders` (6)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/purchase-orders | list_purchase_orders | Bearer | status, is_auto | — | JSON (untyped dict/list) | backend/server.py:5443 (+1 defs) |
| POST | /api/purchase-orders | create_purchase_order | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:5464 (+1 defs) |
| DELETE | /api/purchase-orders/{po_id} | delete_purchase_order | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:5676 (+1 defs) |
| GET | /api/purchase-orders/{po_id} | get_purchase_order | Bearer | — | — | JSON (untyped dict/list) | backend/routes/purchase_orders.py:164 |
| POST | /api/purchase-orders/{po_id}/convert-to-invoice | convert_po_to_invoice | Bearer | invoice_number, invoice_date, payment_status | — | JSON (untyped dict/list) | backend/server.py:5543 |
| PUT | /api/purchase-orders/{po_id}/status | update_purchase_order_status | Bearer | status* | — | JSON (untyped dict/list) | backend/server.py:5515 (+1 defs) |

## `/api/purchase-reports` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/purchase-reports/by-store | get_purchase_by_store | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:13804 |
| GET | /api/purchase-reports/by-supplier | get_purchase_by_supplier | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:13765 |
| GET | /api/purchase-reports/export/excel | export_purchase_report_excel | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:13871 |
| GET | /api/purchase-reports/monthly | get_purchase_monthly | Bearer | year | — | JSON (untyped dict/list) | backend/server.py:13837 |
| GET | /api/purchase-reports/summary | get_purchase_summary | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:13712 (+1 defs) |

## `/api/purchase-returns` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/purchase-returns | list_purchase_returns | Bearer | supplier_id, store_id, status | — | JSON (untyped dict/list) | backend/server.py:13535 |
| POST | /api/purchase-returns | create_purchase_return | Bearer | — | PurchaseReturnCreate: purchase_invoice_id*, supplier_id*, store_id*, return_date*, items*, subtotal*, tax_amount, refund_amount*, return_reason, status, notes | JSON (untyped dict/list) | backend/server.py:13555 |
| GET | /api/purchase-returns/{return_id} | get_purchase_return | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:13576 |
| DELETE | /api/purchase-returns/{return_id} | delete_purchase_return | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:13702 |
| PUT | /api/purchase-returns/{return_id}/status | update_purchase_return_status | Bearer | status* | — | JSON (untyped dict/list) | backend/server.py:13586 |

## `/api/quotations` (7)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/quotations | list_quotations | Bearer | status, customer_id | — | JSON (untyped dict/list) | backend/server.py:12030 (+1 defs) |
| POST | /api/quotations | create_quotation | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12046 (+1 defs) |
| GET | /api/quotations/{quotation_id} | get_quotation | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12068 (+1 defs) |
| PUT | /api/quotations/{quotation_id} | update_quotation | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12075 (+1 defs) |
| DELETE | /api/quotations/{quotation_id} | delete_quotation | Bearer | — | — | JSON (untyped dict/list) | backend/routes/quotations.py:176 |
| POST | /api/quotations/{quotation_id}/convert-to-order | convert_quotation_to_order | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12093 (+1 defs) |
| PUT | /api/quotations/{quotation_id}/status | update_quotation_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12085 (+1 defs) |

## `/api/rbac` (23)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/rbac/access-schedule | get_access_schedule | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4827 |
| POST | /api/rbac/access-schedule | create_access_schedule | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:4839 |
| DELETE | /api/rbac/access-schedule/{schedule_id} | delete_access_schedule | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4881 |
| GET | /api/rbac/activity-log | get_activity_log | Bearer | user_id, action, module, from_date, to_date, limit | — | JSON (untyped dict/list) | backend/server.py:4986 |
| GET | /api/rbac/activity-log/export | export_activity_log | Bearer | from_date*, to_date*, format | — | JSON (untyped dict/list) | backend/server.py:5030 |
| GET | /api/rbac/api-keys | get | Bearer | — | — | JSON (untyped dict/list) | unknown |
| POST | /api/rbac/api-keys | create | Bearer | — | object | JSON (untyped dict/list) | unknown |
| DELETE | /api/rbac/api-keys/{key_id} | revoke | Bearer | — | — | JSON (untyped dict/list) | unknown |
| POST | /api/rbac/bulk-update-permissions | bulk_update_permissions | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:5057 |
| GET | /api/rbac/check-permission | check_user_permission | Bearer | module*, action*, target_user_id | — | JSON (untyped dict/list) | backend/server.py:5100 |
| GET | /api/rbac/ip-whitelist | get_ip_whitelist | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4774 |
| PUT | /api/rbac/ip-whitelist | update_ip_whitelist | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:4793 |
| GET | /api/rbac/login-history | get_login_history | Bearer | user_id, from_date, to_date, status, limit | — | JSON (untyped dict/list) | backend/server.py:4692 |
| GET | /api/rbac/login-history/summary | get_login_summary | Bearer | days | — | JSON (untyped dict/list) | backend/server.py:4735 |
| GET | /api/rbac/permission-templates | get_permission_templates | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4426 |
| POST | /api/rbac/permission-templates | create_permission_template | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:4531 |
| DELETE | /api/rbac/permission-templates/{template_id} | delete_permission_template | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4567 |
| POST | /api/rbac/roles/{role_id}/clone | clone_role | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:4584 |
| GET | /api/rbac/sessions | get_active_sessions | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4622 |
| POST | /api/rbac/sessions/revoke-all/{user_id} | revoke_all_user_sessions | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4677 |
| GET | /api/rbac/sessions/user/{user_id} | get_user_sessions | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4647 |
| DELETE | /api/rbac/sessions/{session_id} | revoke_session | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4663 |
| GET | /api/rbac/stats | get_rbac_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:5148 |

## `/api/real-autoheal` (8)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| DELETE | /api/real-autoheal/clear | clear_real_autoheal_history | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26587 |
| GET | /api/real-autoheal/dashboard | get_real_autoheal_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26515 |
| GET | /api/real-autoheal/errors | get_real_autoheal_errors | Bearer | limit, category | — | JSON (untyped dict/list) | backend/server.py:26568 |
| POST | /api/real-autoheal/fix-error/{error_id} | fix_specific_error | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26593 |
| GET | /api/real-autoheal/fixes | get_real_autoheal_fixes | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:26578 |
| POST | /api/real-autoheal/scan | real_autoheal_scan | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26521 |
| POST | /api/real-autoheal/start-monitoring | start_real_autoheal_monitoring | Bearer | interval | — | JSON (untyped dict/list) | backend/server.py:26553 |
| POST | /api/real-autoheal/stop-monitoring | stop_real_autoheal_monitoring | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:26562 |

## `/api/recycle-bin` (6)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/recycle-bin | get_recycle_bin | Bearer | item_type | — | JSON (untyped dict/list) | backend/server.py:9620 (+1 defs) |
| POST | /api/recycle-bin/auto-delete/run | trigger_auto | Bearer | — | — | JSON (untyped dict/list) | unknown |
| GET | /api/recycle-bin/auto-delete/status | get_auto_delete_job_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9806 (+1 defs) |
| DELETE | /api/recycle-bin/empty | empty_recycle_bin | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9641 (+1 defs) |
| DELETE | /api/recycle-bin/{item_id} | permanently_delete_from_recycle_bin | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9762 |
| POST | /api/recycle-bin/{item_id}/restore | restore_from_recycle_bin | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9684 (+1 defs) |

## `/api/reports` (13)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/reports/ecommerce/conversion | get_conversion_report | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:39952 |
| GET | /api/reports/ecommerce/customers | get_customer_report | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:39900 |
| GET | /api/reports/ecommerce/products | get_product_performance_report | Bearer | start_date, end_date, limit | — | JSON (untyped dict/list) | backend/server.py:39859 |
| GET | /api/reports/ecommerce/sales | get_ecommerce_sales_report | Bearer | start_date, end_date, group_by | — | JSON (untyped dict/list) | backend/server.py:39794 |
| GET | /api/reports/financial/profit-loss | profit_loss_report | Bearer | start_date, end_date | — | JSON (untyped dict/list) | backend/routes/reports.py:272 |
| GET | /api/reports/inventory/movement | stock_movement_report | Bearer | start_date, end_date, item_id | — | JSON (untyped dict/list) | backend/routes/reports.py:228 |
| GET | /api/reports/inventory/stock-levels | stock_levels_report | Bearer | store_id, category_id, low_stock_only | — | JSON (untyped dict/list) | backend/routes/reports.py:182 |
| GET | /api/reports/purchases/summary | purchase_summary_report | Bearer | start_date, end_date, supplier_id | — | JSON (untyped dict/list) | backend/routes/reports.py:126 |
| GET | /api/reports/sales/daily | daily_sales_report | Bearer | date, store_id | — | JSON (untyped dict/list) | backend/routes/reports.py:83 |
| GET | /api/reports/sales/export/excel | export_sales_to_excel | Bearer | payment_type, from_date, to_date, store_id | — | JSON (untyped dict/list) | backend/server.py:26272 |
| GET | /api/reports/sales/export/tally | export_sales_to_tally | Bearer | payment_type, from_date, to_date, store_id, company_name | — | JSON (untyped dict/list) | backend/server.py:26342 |
| GET | /api/reports/sales/summary | sales_summary_report | Bearer | start_date, end_date, store_id | — | JSON (untyped dict/list) | backend/routes/reports.py:28 |
| GET | /api/reports/sales/{payment_type} | get_sales_by_payment | Bearer | from_date, to_date, store_id | — | JSON (untyped dict/list) | backend/server.py:26224 |

## `/api/restock-alerts` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/restock-alerts | list_restock_alerts | Bearer | unread_only | — | JSON (untyped dict/list) | backend/server.py:16999 |
| GET | /api/restock-alerts/count | get_restock_alerts_count | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17009 |
| DELETE | /api/restock-alerts/{alert_id} | delete_restock_alert | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17044 |
| PUT | /api/restock-alerts/{alert_id}/read | mark_restock_alert_read | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17016 |
| PUT | /api/restock-alerts/{alert_id}/resolve | resolve_restock_alert | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:17025 |

## `/api/roles` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/roles | get_roles | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4209 |
| POST | /api/roles | create_role | Bearer | — | RoleCreate: name*, description, permissions | JSON (untyped dict/list) | backend/server.py:4216 |
| PUT | /api/roles/{role_id} | update_role | Bearer | — | RoleCreate: name*, description, permissions | JSON (untyped dict/list) | backend/server.py:4238 |
| DELETE | /api/roles/{role_id} | delete_role | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4257 |

## `/api/runtime-autofix` (8)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/runtime-autofix/clear-errors | clear_runtime_errors | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40262 |
| GET | /api/runtime-autofix/dashboard | get_runtime_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40208 |
| GET | /api/runtime-autofix/error/{error_id} | get_runtime_error_details | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40244 |
| POST | /api/runtime-autofix/rollback/{fix_id} | rollback_runtime_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40253 |
| POST | /api/runtime-autofix/scan | run_runtime_scan | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40214 |
| POST | /api/runtime-autofix/start-monitoring | start_runtime_monitoring | Bearer | interval | — | JSON (untyped dict/list) | backend/server.py:40221 |
| GET | /api/runtime-autofix/stats | get_runtime_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40269 |
| POST | /api/runtime-autofix/stop-monitoring | stop_runtime_monitoring | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40237 |

## `/api/salary-calculator` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/salary-calculator/auto-calculate | auto_calculate_salary | Bearer | employee_id*, month*, year*, working_hours_per_day | — | JSON (untyped dict/list) | backend/server.py:10408 (+1 defs) |

## `/api/salary-structures` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/salary-structures | list_salary_structures | Bearer | employee_id | — | JSON (untyped dict/list) | backend/server.py:10288 |
| POST | /api/salary-structures | create_salary_structure | Bearer | — | SalaryStructureCreate: employee_id*, basic_salary, hra, da, conveyance, medical_allowance, special_allowance, other_allowances, pf_deduction, esi_deduction, tds_deduction, professional_tax … | JSON (untyped dict/list) | backend/server.py:10298 (+1 defs) |

## `/api/sales` (6)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/sales | list_sales | Bearer | store_id, date, customer_id | — | JSON (untyped dict/list) | backend/server.py:15966 |
| POST | /api/sales | create_sale | Bearer | — | SaleCreate: store_id*, customer_id, customer_name, customer_phone, items*, subtotal*, discount_amount, auto_discount_amount, auto_discounts_applied, voucher_code, voucher_discount, loyalty_points_used … | JSON (untyped dict/list) | backend/server.py:16086 |
| POST | /api/sales/sync-offline | sync_offline_sale | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15993 |
| GET | /api/sales/{sale_id} | get_sale | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15986 |
| DELETE | /api/sales/{sale_id} | delete_sale | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:16413 |
| PUT | /api/sales/{sale_id}/cancel | cancel_sale | Bearer | reason | — | JSON (untyped dict/list) | backend/server.py:16349 |

## `/api/sales-deliveries` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/sales-deliveries | list_sales_deliveries | Bearer | status | — | JSON (untyped dict/list) | backend/server.py:15816 |
| POST | /api/sales-deliveries | create_sales_delivery | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:15831 |
| PUT | /api/sales-deliveries/{delivery_id} | update_sales_delivery | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:15863 |
| DELETE | /api/sales-deliveries/{delivery_id} | delete_sales_delivery | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15898 |

## `/api/sales-orders` (7)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/sales-orders | list_sales_orders | Bearer | status, customer_id | — | JSON (untyped dict/list) | backend/server.py:12135 (+1 defs) |
| POST | /api/sales-orders | create_sales_order | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12151 (+1 defs) |
| GET | /api/sales-orders/{order_id} | get_sales_order | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12173 (+1 defs) |
| PUT | /api/sales-orders/{order_id} | update_sales_order | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12181 (+1 defs) |
| DELETE | /api/sales-orders/{order_id} | delete_sales_order | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12244 (+1 defs) |
| POST | /api/sales-orders/{order_id}/convert-to-invoice | convert_order_to_invoice | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12256 (+1 defs) |
| PUT | /api/sales-orders/{order_id}/status | update_sales_order_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12221 (+1 defs) |

## `/api/sales-returns` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/sales-returns | list_sales_returns | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:16794 |
| POST | /api/sales-returns | create_sales_return | Bearer | — | SaleReturnCreate: invoice_id*, invoice_number, customer_id, customer_name, type, return_items, exchange_items, return_amount, exchange_amount, difference_amount, refund_method, reason … | JSON (untyped dict/list) | backend/server.py:16800 |
| GET | /api/sales-returns/{return_id} | get_sales_return | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:16919 |
| DELETE | /api/sales-returns/{return_id} | delete_sales_return | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17050 |
| PUT | /api/sales-returns/{return_id}/status | update_sales_return_status | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:16927 |

## `/api/security` (9)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/security/alerts | get_security_alerts | Bearer | limit, unacknowledged_only | — | JSON (untyped dict/list) | backend/server.py:2890 |
| POST | /api/security/alerts/acknowledge-all | acknowledge_all_alerts | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:2940 |
| POST | /api/security/alerts/{alert_id}/acknowledge | acknowledge_alert | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:2920 (+1 defs) |
| GET | /api/security/audit-log | get_security_audit_log | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:20486 |
| POST | /api/security/mfa/disable | disable_mfa | Bearer | — | Body_disable_mfa_api_security_mfa_disable_post: code* | JSON (untyped dict/list) | backend/server.py:20447 |
| POST | /api/security/mfa/setup | setup_mfa | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:20310 |
| GET | /api/security/mfa/status | get_mfa_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:20294 |
| POST | /api/security/mfa/validate | validate_mfa_for_operation | Bearer | — | Body_validate_mfa_for_operation_api_security_mfa_validate_post: code*, operation* | JSON (untyped dict/list) | backend/server.py:20395 |
| POST | /api/security/mfa/verify | verify_mfa | Bearer | — | Body_verify_mfa_api_security_mfa_verify_post: code* | JSON (untyped dict/list) | backend/server.py:20345 |

## `/api/self-healing` (15)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/self-healing/critical-modules | get_critical_modules | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:41495 |
| PUT | /api/self-healing/critical-modules/{module_id}/protection | update_module_protection | Bearer | protection_level* | — | JSON (untyped dict/list) | backend/server.py:41506 |
| GET | /api/self-healing/dashboard | get_self_healing_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:41422 |
| GET | /api/self-healing/errors | get_detected_errors | Bearer | limit, severity, category, status | — | JSON (untyped dict/list) | backend/server.py:24475 (+1 defs) |
| POST | /api/self-healing/handle-error | handle_error_auto_heal | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:41433 |
| GET | /api/self-healing/health | get_system_health | Bearer | — | — | JSON (untyped dict/list) | backend/self_healing_core/health_monitor.py:424 (+3 defs) |
| GET | /api/self-healing/learning-stats | get_learning_stats | Bearer | hours | — | JSON (untyped dict/list) | backend/self_healing_core/learning_engine.py:474 (+3 defs) |
| GET | /api/self-healing/operation/{operation_id} | get_healing_operation | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:41463 |
| GET | /api/self-healing/patterns | get_error_patterns | Bearer | min_occurrences | — | JSON (untyped dict/list) | backend/server.py:41549 |
| GET | /api/self-healing/reliable-patterns | get_reliable_patterns | Bearer | — | — | JSON (untyped dict/list) | backend/self_healing_core/learning_engine.py:432 (+1 defs) |
| GET | /api/self-healing/rollback-stats | get_rollback_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:41588 |
| POST | /api/self-healing/rollback/{fix_id} | trigger_manual_rollback | Bearer | reason | — | JSON (untyped dict/list) | backend/server.py:41599 |
| GET | /api/self-healing/sandbox-results | get_sandbox_test_results | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:41635 |
| POST | /api/self-healing/toggle-auto-heal | toggle_auto_heal | Bearer | enabled* | — | JSON (untyped dict/list) | backend/server.py:41481 |
| GET | /api/self-healing/violations | get_protection_violations | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:41649 |

## `/api/settings` (17)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/settings/auto-reorder | get_auto_reorder_settings | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:5394 |
| PUT | /api/settings/auto-reorder | update_auto_reorder_settings | Bearer | enabled, default_reorder_multiplier, auto_approve, notify_on_creation | — | JSON (untyped dict/list) | backend/server.py:5412 |
| GET | /api/settings/business | get_business_profile | Bearer | — | — | JSON (untyped dict/list) | backend/routes/settings.py:119 |
| PUT | /api/settings/business | update_business_profile | Bearer | — | — | JSON (untyped dict/list) | backend/routes/settings.py:131 |
| GET | /api/settings/notifications | get_notification_settings | Bearer | — | — | JSON (untyped dict/list) | backend/routes/settings.py:262 |
| PUT | /api/settings/notifications | update_notification_settings | Bearer | — | — | JSON (untyped dict/list) | backend/routes/settings.py:279 |
| GET | /api/settings/payment | get_payment_settings | Bearer | — | — | JSON (untyped dict/list) | backend/routes/settings.py:218 |
| PUT | /api/settings/payment | update_payment_settings | Bearer | — | — | JSON (untyped dict/list) | backend/routes/settings.py:233 |
| GET | /api/settings/sensitivity | get_sensitivity_settings | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:3276 |
| PUT | /api/settings/sensitivity | update_sensitivity_settings | Bearer | — | array | JSON (untyped dict/list) | backend/server.py:3352 |
| GET | /api/settings/sensitivity/check | check_sensitivity_required | Bearer | action_type*, amount, count | — | JSON (untyped dict/list) | backend/server.py:3378 |
| GET | /api/settings/stores | list_stores | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7647 (+1 defs) |
| POST | /api/settings/stores | create_store | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7660 (+1 defs) |
| PUT | /api/settings/stores/{store_id} | update_store | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7674 (+1 defs) |
| DELETE | /api/settings/stores/{store_id} | delete_store | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7680 (+1 defs) |
| GET | /api/settings/tax | get_tax_settings | Bearer | — | — | JSON (untyped dict/list) | backend/routes/settings.py:171 |
| PUT | /api/settings/tax | update_tax_settings | Bearer | — | — | JSON (untyped dict/list) | backend/routes/settings.py:187 |

## `/api/shifts` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/shifts | list_shifts | Bearer | — | — | JSON (untyped dict/list) | backend/routes/hr.py:239 |
| POST | /api/shifts | create_shift | Bearer | — | — | JSON (untyped dict/list) | backend/routes/hr.py:249 |
| PUT | /api/shifts/{shift_id} | update_shift | Bearer | — | — | JSON (untyped dict/list) | backend/routes/hr.py:274 |
| DELETE | /api/shifts/{shift_id} | delete_shift | Bearer | — | — | JSON (untyped dict/list) | backend/routes/hr.py:302 |

## `/api/size-charts` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/size-charts | get_size_charts | None declared | — | — | JSON (untyped dict/list) | backend/server.py:39268 |
| GET | /api/size-charts/{category} | get_category_size_chart | None declared | — | — | JSON (untyped dict/list) | backend/server.py:39277 |

## `/api/size-prediction` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/size-prediction/analytics | get_size_analytics | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:39310 |
| POST | /api/size-prediction/bulk | bulk_size_prediction | Bearer | — | array | JSON (untyped dict/list) | backend/server.py:39383 |
| GET | /api/size-prediction/{customer_id} | get_ai_size_prediction | Bearer | category | — | JSON (untyped dict/list) | backend/server.py:39400 |

## `/api/size-recommendation` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/size-recommendation | get_size_recommendation | None declared | — | Body_get_size_recommendation_api_size_recommendation_post: category*, measurements* | JSON (untyped dict/list) | backend/server.py:39289 |

## `/api/smart-scanner` (6)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/smart-scanner/document | process_any_document | Bearer | document_type, store_id | Body_process_any_document_api_smart_scanner_document_post: file* | JSON (untyped dict/list) | backend/server.py:18524 |
| POST | /api/smart-scanner/document-v2 | scan_document_v2 | Bearer | — | Body_scan_document_v2_api_smart_scanner_document_v2_post: file*, store_id, document_type | JSON (untyped dict/list) | backend/server.py:19060 |
| POST | /api/smart-scanner/excel | process_excel_upload | Bearer | store_id | Body_process_excel_upload_api_smart_scanner_excel_post: file* | JSON (untyped dict/list) | backend/server.py:18431 |
| POST | /api/smart-scanner/import | import_scanned_items | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:18874 |
| POST | /api/smart-scanner/import-v2 | import_scanned_items_v2 | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:19216 |
| POST | /api/smart-scanner/invoice | process_invoice_scan | Bearer | store_id | Body_process_invoice_scan_api_smart_scanner_invoice_post: file* | JSON (untyped dict/list) | backend/server.py:18758 |

## `/api/stock-alerts` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/stock-alerts | list_stock_alerts | Bearer | read | — | JSON (untyped dict/list) | backend/server.py:15917 (+1 defs) |
| GET | /api/stock-alerts/count | get_stock_alerts_count | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15932 (+1 defs) |
| PUT | /api/stock-alerts/read-all | mark_all_alerts_read | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15948 (+1 defs) |
| DELETE | /api/stock-alerts/{alert_id} | delete_alert | Bearer | — | — | JSON (untyped dict/list) | backend/routes/stock.py:282 |
| PUT | /api/stock-alerts/{alert_id}/read | mark_alert_read | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15939 (+1 defs) |

## `/api/stock-audit-trail` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/stock-audit-trail | get_stock_audit_trail | Bearer | item_id, variant_id, store_id, movement_type, reference_type, start_date, end_date, limit, offset | — | JSON (untyped dict/list) | backend/server.py:7280 |
| POST | /api/stock-audit-trail/manual-adjustment | create_manual_stock_adjustment | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:7427 |
| GET | /api/stock-audit-trail/summary | get_stock_audit_summary | Bearer | item_id, store_id, start_date, end_date | — | JSON (untyped dict/list) | backend/server.py:7354 |

## `/api/stock-receiver` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/stock-receiver/incoming | get_incoming_transfers | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15495 |
| POST | /api/stock-receiver/receive | receive_stock_at_store | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:15523 |
| POST | /api/stock-receiver/reject/{transfer_id} | reject_incoming_transfer | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:15682 |

## `/api/stock-transfers` (9)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/stock-transfers | list_stock_transfers | Bearer | status | — | JSON (untyped dict/list) | backend/server.py:15064 (+1 defs) |
| POST | /api/stock-transfers | create_stock_transfer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15074 (+1 defs) |
| POST | /api/stock-transfers/bulk-delete | bulk_delete_stock_transfers | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:15710 |
| GET | /api/stock-transfers/pending-receipt | get_pending_receipt_transfers | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15384 |
| DELETE | /api/stock-transfers/{transfer_id} | delete_stock_transfer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15402 (+1 defs) |
| PUT | /api/stock-transfers/{transfer_id}/approve | approve_stock_transfer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15097 (+1 defs) |
| PUT | /api/stock-transfers/{transfer_id}/complete | complete_stock_transfer | Bearer | — | — | JSON (untyped dict/list) | backend/routes/stock.py:153 |
| PUT | /api/stock-transfers/{transfer_id}/receive | receive_stock_transfer | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:15334 |
| PUT | /api/stock-transfers/{transfer_id}/reject | reject_stock_transfer | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:15321 (+1 defs) |

## `/api/store` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/store/categories | get_store_categories | None declared | tenant_id | — | JSON (untyped dict/list) | backend/server.py:7631 |
| GET | /api/store/product/{product_id} | get_store_product | None declared | — | — | JSON (untyped dict/list) | backend/server.py:7596 |
| GET | /api/store/products | get_store_products | None declared | tenant_id, category, search, limit | — | JSON (untyped dict/list) | backend/server.py:7508 |

## `/api/storefront` (10)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/storefront/webhook/stripe | stripe_webhook | None declared | — | — | JSON (untyped dict/list) | backend/server.py:30963 (+1 defs) |
| GET | /api/storefront/{tenant_slug} | get_storefront | None declared | — | — | JSON (untyped dict/list) | backend/server.py:34018 |
| GET | /api/storefront/{tenant_slug}/blog | get_public_blog_posts | None declared | category, tag, skip, limit | — | JSON (untyped dict/list) | backend/server.py:35514 |
| GET | /api/storefront/{tenant_slug}/blog/{post_slug} | get_public_blog | None declared | — | — | JSON (untyped dict/list) | unknown |
| POST | /api/storefront/{tenant_slug}/cart/validate | validate_cart | None declared | — | array | JSON (untyped dict/list) | backend/server.py:34232 |
| GET | /api/storefront/{tenant_slug}/categories | get_storefront_categories | None declared | — | — | JSON (untyped dict/list) | backend/server.py:34201 |
| POST | /api/storefront/{tenant_slug}/checkout | create_checkout | None declared | — | server__CheckoutRequest__2: cart_items*, customer_name*, customer_email*, customer_phone, shipping_address, billing_address, payment_method, notes, store_id | JSON (untyped dict/list) | backend/server.py:34320 |
| GET | /api/storefront/{tenant_slug}/order/{order_id} | get_order_status | None declared | email* | — | JSON (untyped dict/list) | backend/server.py:34503 |
| GET | /api/storefront/{tenant_slug}/products | get_storefront_products | None declared | category_id, search, min_price, max_price, sort_by, skip, limit | — | JSON (untyped dict/list) | backend/server.py:34087 |
| GET | /api/storefront/{tenant_slug}/products/{item_id} | get_storefront_product | None declared | — | — | JSON (untyped dict/list) | backend/server.py:34162 |

## `/api/stores` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/stores | list_stores | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7647 (+1 defs) |
| POST | /api/stores | create_store | Bearer | — | StoreCreate: name*, code*, address, phone, manager_name, is_warehouse | JSON (untyped dict/list) | backend/server.py:7660 (+1 defs) |
| GET | /api/stores/{store_id} | get_store | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7653 |
| PUT | /api/stores/{store_id} | update_store | Bearer | — | StoreCreate: name*, code*, address, phone, manager_name, is_warehouse | JSON (untyped dict/list) | backend/server.py:7674 (+1 defs) |
| DELETE | /api/stores/{store_id} | delete_store | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7680 (+1 defs) |

## `/api/subscriptions` (17)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/subscriptions/analytics | get_subscription_analytics_endpoint | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31862 |
| GET | /api/subscriptions/analytics/churn | get_churn_analytics | Bearer | months | — | JSON (untyped dict/list) | backend/server.py:31879 |
| GET | /api/subscriptions/analytics/plan-usage | get_plan_usage_analytics | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31892 |
| GET | /api/subscriptions/analytics/revenue-trends | get_revenue_trends_endpoint | Bearer | period | — | JSON (untyped dict/list) | backend/server.py:31870 |
| POST | /api/subscriptions/cancel | cancel_subscription_endpoint | Bearer | — | Body_cancel_subscription_endpoint_api_subscriptions_cancel_post: reason, immediate | JSON (untyped dict/list) | backend/server.py:31810 |
| POST | /api/subscriptions/change-plan | change_subscription_plan | Bearer | — | Body_change_subscription_plan_api_subscriptions_change_plan_post: new_plan_id*, immediate | JSON (untyped dict/list) | backend/server.py:31786 |
| POST | /api/subscriptions/create | create_subscription_endpoint | Bearer | — | SubscriptionCreate: plan_id*, billing_cycle, auto_renew, coupon_code | JSON (untyped dict/list) | backend/server.py:31743 |
| GET | /api/subscriptions/current | get_current_subscription | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31834 |
| GET | /api/subscriptions/history | get_subscription_history | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:31845 |
| POST | /api/subscriptions/plans/master | create_master_plan | Bearer | — | PlanMasterCreate: plan_code*, name*, description, base_price, currency, billing_interval, billing_interval_count, features, limits, renewal_config, trial_days, is_popular … | JSON (untyped dict/list) | backend/server.py:31640 |
| GET | /api/subscriptions/plans/master | get_all_master_plans | Bearer | include_inactive | — | JSON (untyped dict/list) | backend/server.py:31665 |
| PUT | /api/subscriptions/plans/master/{plan_id} | update_master_plan | Bearer | — | PlanMasterUpdate: name, description, base_price, currency, billing_interval, billing_interval_count, features, limits, renewal_config, trial_days, is_popular, display_order … | JSON (untyped dict/list) | backend/server.py:31652 |
| GET | /api/subscriptions/plans/master/{plan_id} | get_master_plan_detail | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31674 |
| DELETE | /api/subscriptions/plans/master/{plan_id} | delete_master_plan | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31711 |
| GET | /api/subscriptions/plans/master/{plan_id}/versions | get_plan_versions | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31698 (+1 defs) |
| GET | /api/subscriptions/plans/public | get_public_plans | None declared | — | — | JSON (untyped dict/list) | backend/server.py:31922 |
| POST | /api/subscriptions/renew | renew_subscription_endpoint | Bearer | — | SubscriptionRenewal: payment_method_id, apply_discount | JSON (untyped dict/list) | backend/server.py:31763 |

## `/api/superadmin` (73)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/superadmin/admins | list_admins | Bearer | skip, limit, search, status | — | JSON (untyped dict/list) | backend/server.py:28765 |
| POST | /api/superadmin/admins | create_admin | Bearer | — | AdminCreate: email*, password*, name*, business_name*, business_type, phone, address, plan | JSON (untyped dict/list) | backend/server.py:28810 |
| GET | /api/superadmin/admins-needing-upgrades | get_admins_needing_upgrades | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31948 |
| GET | /api/superadmin/admins/{admin_id} | get_admin_details | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:28885 |
| PUT | /api/superadmin/admins/{admin_id} | update_admin | Bearer | — | AdminUpdate: name, business_name, phone, address, plan, is_active | JSON (untyped dict/list) | backend/server.py:28944 |
| GET | /api/superadmin/admins/{admin_id}/modules | get_admin_modules | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29856 |
| PUT | /api/superadmin/admins/{admin_id}/modules | update_admin_modules | Bearer | — | ModuleUpdate: enabled_modules* | JSON (untyped dict/list) | backend/server.py:29894 |
| POST | /api/superadmin/admins/{admin_id}/modules/reset | reset_admin_modules | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29972 |
| PUT | /api/superadmin/admins/{admin_id}/plan | change_admin_plan | Bearer | — | Body_change_admin_plan_api_superadmin_admins__admin_id__plan_put: plan_id* | JSON (untyped dict/list) | backend/server.py:32070 |
| PUT | /api/superadmin/admins/{admin_id}/status | toggle_admin_status | Bearer | — | Body_toggle_admin_status_api_superadmin_admins__admin_id__status_put: is_active* | JSON (untyped dict/list) | backend/server.py:28977 |
| POST | /api/superadmin/admins/{admin_id}/users | create_tenant_user | Bearer | — | TenantUserCreate: email*, password*, name*, role, store_ids | JSON (untyped dict/list) | backend/server.py:29610 |
| PUT | /api/superadmin/admins/{admin_id}/users/{user_id} | update_tenant_user | Bearer | — | TenantUserUpdate: name, role, store_ids, is_active | JSON (untyped dict/list) | backend/server.py:29678 |
| DELETE | /api/superadmin/admins/{admin_id}/users/{user_id} | delete_tenant_user | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29745 |
| POST | /api/superadmin/admins/{admin_id}/users/{user_id}/reset-password | reset_tenant_user_password | Bearer | — | Body_reset_tenant_user_password_api_superadmin_admins__admin_id__users__user_id__reset_password_post: new_password* | JSON (untyped dict/list) | backend/server.py:29791 |
| POST | /api/superadmin/ai-agent/chat | ai_agent_chat | Bearer | — | AIAgentChatRequest: message*, session_id | JSON (untyped dict/list) | backend/server.py:29249 |
| GET | /api/superadmin/ai-agent/history/{session_id} | get_ai_agent_history | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:29280 |
| DELETE | /api/superadmin/ai-agent/session/{session_id} | delete_ai_agent_session | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29333 |
| GET | /api/superadmin/ai-agent/sessions | get_ai_agent_sessions | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:29308 |
| GET | /api/superadmin/ai-agent/status | get_ai_agent_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29293 |
| POST | /api/superadmin/ai-dev/deployments/{deployment_id}/rollback | rollback_deployment | Bearer | — | — | JSON (untyped dict/list) | backend/self_healing_core/canary_deployer.py:400 (+2 defs) |
| POST | /api/superadmin/ai-dev/generate | generate_module | Bearer | — | AIDevGenerateRequest: prompt*, module_type, module_name*, description, include_frontend, include_backend, include_database, target_entities, additional_context | JSON (untyped dict/list) | backend/server.py:29383 (+1 defs) |
| GET | /api/superadmin/ai-dev/learning-stats | get_learning_stats | Bearer | — | — | JSON (untyped dict/list) | backend/self_healing_core/learning_engine.py:474 (+3 defs) |
| GET | /api/superadmin/ai-dev/modules | list_ai_dev_modules | Bearer | status, limit | — | JSON (untyped dict/list) | backend/server.py:29416 |
| GET | /api/superadmin/ai-dev/modules/{module_id} | get_ai_dev_module | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29428 |
| DELETE | /api/superadmin/ai-dev/modules/{module_id} | delete_ai_dev_module | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29546 |
| POST | /api/superadmin/ai-dev/modules/{module_id}/deploy | deploy_module | Bearer | auto_integrate | — | JSON (untyped dict/list) | backend/server.py:29511 (+1 defs) |
| POST | /api/superadmin/ai-dev/modules/{module_id}/feedback | submit_module_feedback | Bearer | — | AIDevFeedbackRequest: rating*, comments | JSON (untyped dict/list) | backend/server.py:29559 |
| POST | /api/superadmin/ai-dev/modules/{module_id}/improve | improve_ai_dev_module | Bearer | — | AIDevImproveRequest: feedback* | JSON (untyped dict/list) | backend/server.py:29456 |
| GET | /api/superadmin/ai-dev/modules/{module_id}/preview | get_module_preview | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29441 |
| POST | /api/superadmin/ai-dev/modules/{module_id}/sandbox | create_sandbox | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29474 (+1 defs) |
| POST | /api/superadmin/ai-dev/sandbox/{sandbox_id}/test | run_sandbox_tests | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29494 (+1 defs) |
| GET | /api/superadmin/ai-dev/templates | get_ai_dev_templates | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29373 |
| GET | /api/superadmin/audit-log | get_superadmin_audit_log | Bearer | skip, limit, action | — | JSON (untyped dict/list) | backend/server.py:30482 |
| POST | /api/superadmin/backup-codes/generate | generate_backup_codes | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:23220 (+1 defs) |
| GET | /api/superadmin/backup-codes/status | get_backup_codes_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:23256 (+1 defs) |
| GET | /api/superadmin/dashboard | get_superadmin_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:28672 |
| GET | /api/superadmin/errors | get_all_errors | Bearer | category, severity, source, is_resolved, search, limit, skip | — | JSON (untyped dict/list) | backend/server.py:29105 |
| GET | /api/superadmin/errors/notifications/list | get_error_notifications | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:29200 |
| POST | /api/superadmin/errors/notifications/read-all | mark_all_notifications_read | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29225 (+1 defs) |
| POST | /api/superadmin/errors/notifications/{notification_id}/read | mark_notification_read | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25170 (+3 defs) |
| GET | /api/superadmin/errors/stats | get_error_stats | Bearer | days | — | JSON (untyped dict/list) | backend/self_healing_core/error_detection.py:632 (+1 defs) |
| GET | /api/superadmin/errors/{error_id} | get_error_detail | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29143 |
| POST | /api/superadmin/errors/{error_id}/acknowledge | acknowledge_error | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29172 (+2 defs) |
| POST | /api/superadmin/errors/{error_id}/fix | apply_error_fix | Bearer | notes | — | JSON (untyped dict/list) | backend/server.py:24537 (+1 defs) |
| POST | /api/superadmin/errors/{error_id}/ignore | ignore_error | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29186 (+1 defs) |
| POST | /api/superadmin/exit-impersonation | exit_impersonation | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29057 |
| POST | /api/superadmin/god-mode/change-role | god_mode_change_role | Bearer | — | Body_god_mode_change_role_api_superadmin_god_mode_change_role_post: target_user_id*, new_role* | JSON (untyped dict/list) | backend/server.py:23602 |
| POST | /api/superadmin/god-mode/delete-tenant-data | god_mode_delete_tenant_data | Bearer | — | Body_god_mode_delete_tenant_data_api_superadmin_god_mode_delete_tenant_data_post: tenant_id*, confirm | JSON (untyped dict/list) | backend/server.py:23500 |
| POST | /api/superadmin/god-mode/force-logout | god_mode_force_logout | Bearer | — | Body_god_mode_force_logout_api_superadmin_god_mode_force_logout_post: user_id, tenant_id, all_users | JSON (untyped dict/list) | backend/server.py:23370 |
| POST | /api/superadmin/god-mode/freeze-tenant | god_mode_freeze_tenant | Bearer | — | Body_god_mode_freeze_tenant_api_superadmin_god_mode_freeze_tenant_post: tenant_id* | JSON (untyped dict/list) | backend/server.py:23404 |
| POST | /api/superadmin/god-mode/generate-backup-codes | god_mode_generate_backup_codes | Bearer | — | string | JSON (untyped dict/list) | backend/server.py:23555 |
| POST | /api/superadmin/god-mode/impersonate | god_mode_impersonate | Bearer | — | string | JSON (untyped dict/list) | backend/server.py:23460 |
| POST | /api/superadmin/god-mode/reset-password | god_mode_reset_password | Bearer | — | Body_god_mode_reset_password_api_superadmin_god_mode_reset_password_post: user_id*, new_password* | JSON (untyped dict/list) | backend/server.py:23333 |
| GET | /api/superadmin/god-mode/system-health | god_mode_system_health | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:23649 |
| POST | /api/superadmin/god-mode/unfreeze-tenant | god_mode_unfreeze_tenant | Bearer | — | Body_god_mode_unfreeze_tenant_api_superadmin_god_mode_unfreeze_tenant_post: tenant_id* | JSON (untyped dict/list) | backend/server.py:23436 |
| POST | /api/superadmin/impersonate/{admin_id} | impersonate_admin | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29012 |
| GET | /api/superadmin/market-analytics | get_market_analytics | Bearer | period | — | JSON (untyped dict/list) | backend/server.py:30370 |
| GET | /api/superadmin/modules | get_all_modules | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:29848 |
| GET | /api/superadmin/modules/stats | get_module_usage_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:30010 |
| GET | /api/superadmin/plan-requests | get_all_plan_requests | Bearer | status | — | JSON (untyped dict/list) | backend/server.py:31353 |
| POST | /api/superadmin/plan-requests/{request_id}/approve | approve_plan_request | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31370 |
| POST | /api/superadmin/plan-requests/{request_id}/mark-paid | mark_request_paid | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31517 |
| POST | /api/superadmin/plan-requests/{request_id}/reject | reject_plan_request | Bearer | reason | — | JSON (untyped dict/list) | backend/server.py:31468 |
| GET | /api/superadmin/plans | get_all_plans_admin | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:30086 |
| POST | /api/superadmin/plans | create_plan | Bearer | — | PlanCreate: id*, name*, price*, currency, interval, features, limits, is_active, is_popular, description, trial_days | JSON (untyped dict/list) | backend/server.py:30136 (+1 defs) |
| GET | /api/superadmin/plans/{plan_id} | get_plan_details_admin | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:30110 |
| PUT | /api/superadmin/plans/{plan_id} | update_plan | Bearer | — | PlanUpdate: name, price, currency, interval, features, limits, is_active, is_popular, description, trial_days | JSON (untyped dict/list) | backend/server.py:30188 (+1 defs) |
| DELETE | /api/superadmin/plans/{plan_id} | delete_plan | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:30245 |
| POST | /api/superadmin/plans/{plan_id}/duplicate | duplicate_plan | Bearer | — | Body_duplicate_plan_api_superadmin_plans__plan_id__duplicate_post: new_id*, new_name* | JSON (untyped dict/list) | backend/server.py:30289 |
| GET | /api/superadmin/profile | get_superadmin_profile | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:23089 |
| PUT | /api/superadmin/profile | update_superadmin_profile | Bearer | — | SuperAdminProfileUpdate: name, email, current_password, new_password | JSON (untyped dict/list) | backend/server.py:23017 |
| GET | /api/superadmin/subscriptions | get_all_subscriptions | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:31608 |
| GET | /api/superadmin/subscriptions/stats | get_subscription_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:30339 |

## `/api/supplier-ledger` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/supplier-ledger | get_supplier_ledger_list | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:14059 |
| GET | /api/supplier-ledger/{supplier_id} | get_supplier_ledger_detail | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:14140 |

## `/api/suppliers` (7)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/suppliers | list_suppliers | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:8497 |
| POST | /api/suppliers | create_supplier | Bearer | — | SupplierCreate: name*, contact_person, phone, email, address, gst_number, state, city, pincode | JSON (untyped dict/list) | backend/server.py:8580 |
| POST | /api/suppliers/import | import_suppliers | Bearer | — | Body_import_suppliers_api_suppliers_import_post: file* | JSON (untyped dict/list) | backend/server.py:6491 |
| POST | /api/suppliers/sync-ledgers | sync_supplier_ledgers | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:8657 |
| GET | /api/suppliers/with-ledgers | list_suppliers_with_ledgers | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:8514 |
| PUT | /api/suppliers/{supplier_id} | update_supplier | Bearer | — | SupplierCreate: name*, contact_person, phone, email, address, gst_number, state, city, pincode | JSON (untyped dict/list) | backend/server.py:8631 |
| DELETE | /api/suppliers/{supplier_id} | delete_supplier | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:8637 |

## `/api/syntax-autofix` (6)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/syntax-autofix/dashboard | get_syntax_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40147 |
| POST | /api/syntax-autofix/fix-all | fix_all_syntax_errors | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40189 |
| POST | /api/syntax-autofix/scan | run_syntax_scan | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40153 |
| POST | /api/syntax-autofix/start-monitoring | start_syntax_monitoring | Bearer | interval | — | JSON (untyped dict/list) | backend/server.py:40160 |
| GET | /api/syntax-autofix/stats | get_syntax_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40183 |
| POST | /api/syntax-autofix/stop-monitoring | stop_syntax_monitoring | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40176 |

## `/api/system` (3)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/system/cleanup | system_cleanup | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:17799 |
| GET | /api/system/health | get_system_health | Bearer | — | — | JSON (untyped dict/list) | backend/self_healing_core/health_monitor.py:424 (+3 defs) |
| POST | /api/system/log-error | log_client_error | Bearer | error, context, url | — | JSON (untyped dict/list) | backend/server.py:17943 |

## `/api/tasks` (9)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/tasks | list_tasks | Bearer | department, status, priority, task_type, assigned_to, search | — | JSON (untyped dict/list) | backend/server.py:25632 (+1 defs) |
| POST | /api/tasks | create_task | Bearer | — | TaskCreate: title*, description, department, assigned_to, assigned_to_name, assigned_employees, assigned_by_name, priority, task_type, start_date, due_date, estimated_hours … | JSON (untyped dict/list) | backend/server.py:25679 (+2 defs) |
| GET | /api/tasks/department-stats | get_department_task_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25621 |
| GET | /api/tasks/statistics | get_task_statistics | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25610 |
| GET | /api/tasks/{task_id} | get_task | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25653 (+1 defs) |
| PUT | /api/tasks/{task_id} | update_task | Bearer | — | TaskUpdate: title, description, department, assigned_to, assigned_to_name, assigned_employees, priority, task_type, start_date, due_date, estimated_hours, status … | JSON (untyped dict/list) | backend/server.py:25691 (+1 defs) |
| DELETE | /api/tasks/{task_id} | delete_task | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25709 (+1 defs) |
| GET | /api/tasks/{task_id}/history | get_task_history | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25668 (+1 defs) |
| GET | /api/tasks/{task_id}/pdf | generate_task_pdf | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:25725 |

## `/api/team-chat` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/team-chat/messages | get_team_chat_messages | Bearer | limit, before_id | — | JSON (untyped dict/list) | backend/server.py:7687 |
| POST | /api/team-chat/messages | send_team_chat_message | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:7712 |
| DELETE | /api/team-chat/messages/{message_id} | delete_team_chat_message | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7746 |
| POST | /api/team-chat/typing | send_typing_indicator | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:7794 |
| GET | /api/team-chat/users-online | get_chat_users_online | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:7769 |

## `/api/tiered-discounts` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/tiered-discounts | list_tiered_discounts | Bearer | active_only | — | JSON (untyped dict/list) | backend/server.py:13199 |
| POST | /api/tiered-discounts | create_tiered_discount | Bearer | — | TieredDiscountCreate: name*, discount_type, tiers*, applicable_item_ids, applicable_category_ids, valid_from*, valid_until*, stackable, description, active, is_global, auto_apply … | JSON (untyped dict/list) | backend/server.py:13213 |
| GET | /api/tiered-discounts/calculate | calculate_tiered_discount | Bearer | cart_total, item_quantity, category_id, store_id, apply_on | — | JSON (untyped dict/list) | backend/server.py:13240 |
| PUT | /api/tiered-discounts/{discount_id} | update_tiered_discount | Bearer | — | TieredDiscountCreate: name*, discount_type, tiers*, applicable_item_ids, applicable_category_ids, valid_from*, valid_until*, stackable, description, active, is_global, auto_apply … | JSON (untyped dict/list) | backend/server.py:13227 |
| DELETE | /api/tiered-discounts/{discount_id} | delete_tiered_discount | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:13235 |

## `/api/training` (19)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/training/analytics | get_training_analytics | Bearer | — | — | JSON (untyped dict/list) | backend/training_system.py:759 (+1 defs) |
| POST | /api/training/chat/{message_id}/pin | pin_chat_message | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32314 |
| GET | /api/training/recordings | get_recordings | Bearer | limit | — | JSON (untyped dict/list) | backend/training_system.py:704 (+1 defs) |
| POST | /api/training/sessions | create_training_session | Bearer | — | SessionCreate: title*, description, session_type, scheduled_start*, duration_minutes, max_participants, enable_recording, enable_chat, enable_screen_share, enable_breakout_rooms, is_tenant_wide, invited_user_ids … | JSON (untyped dict/list) | backend/server.py:32130 |
| GET | /api/training/sessions | get_training_sessions | Bearer | status, session_type, limit | — | JSON (untyped dict/list) | backend/server.py:32151 |
| GET | /api/training/sessions/{session_id} | get_training_session | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32170 |
| PUT | /api/training/sessions/{session_id} | update_training_session | Bearer | — | SessionUpdate: title, description, scheduled_start, duration_minutes, max_participants, enable_recording, enable_chat, enable_breakout_rooms | JSON (untyped dict/list) | backend/server.py:32182 |
| GET | /api/training/sessions/{session_id}/attendance | get_session_attendance | Bearer | include_no_shows | — | JSON (untyped dict/list) | backend/server.py:32271 |
| POST | /api/training/sessions/{session_id}/breakout-rooms | create_breakout_room | Bearer | — | BreakoutRoomCreate: name*, participant_ids | JSON (untyped dict/list) | backend/training_system.py:637 (+1 defs) |
| POST | /api/training/sessions/{session_id}/breakout-rooms/close | close_breakout_rooms | Bearer | — | — | JSON (untyped dict/list) | backend/training_system.py:686 (+1 defs) |
| POST | /api/training/sessions/{session_id}/cancel | cancel_training_session | Bearer | — | application/json | JSON (untyped dict/list) | backend/server.py:32226 |
| POST | /api/training/sessions/{session_id}/chat | send_chat_message | Bearer | — | ChatMessage: content*, reply_to_id | JSON (untyped dict/list) | backend/training_system.py:553 (+3 defs) |
| GET | /api/training/sessions/{session_id}/chat | get_chat_messages | Bearer | limit, before_id | — | JSON (untyped dict/list) | backend/training_system.py:597 (+2 defs) |
| POST | /api/training/sessions/{session_id}/end | end_training_session | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32213 |
| POST | /api/training/sessions/{session_id}/join | join_training_session | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32240 |
| POST | /api/training/sessions/{session_id}/leave | leave_training_session | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32258 |
| POST | /api/training/sessions/{session_id}/recording | set_recording_url | Bearer | — | string | JSON (untyped dict/list) | backend/training_system.py:733 (+1 defs) |
| POST | /api/training/sessions/{session_id}/start | start_training_session | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32200 |
| GET | /api/training/upcoming | get_upcoming_sessions | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:32400 |

## `/api/trash` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/trash | get_trash | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:20506 |
| DELETE | /api/trash/empty | empty_trash | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:20556 |
| DELETE | /api/trash/{item_id} | permanent | Bearer | — | — | JSON (untyped dict/list) | unknown |
| POST | /api/trash/{item_id}/restore | restore_from_trash | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:20521 |

## `/api/ui-blink` (15)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/ui-blink/auto-config | get_blink_auto_config | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24318 |
| POST | /api/ui-blink/auto-config | update_blink_auto_config | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:24334 |
| POST | /api/ui-blink/auto-fix | auto_fix_all_blink_issues | Bearer | dry_run | — | JSON (untyped dict/list) | backend/server.py:24258 |
| GET | /api/ui-blink/dashboard | get_blink_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24299 |
| POST | /api/ui-blink/enable-auto | enable_blink_auto_mode | Bearer | enable, apply_safe_only | — | JSON (untyped dict/list) | backend/server.py:24351 |
| GET | /api/ui-blink/fixes | get_blink_fixes | Bearer | status | — | JSON (untyped dict/list) | backend/server.py:24207 |
| POST | /api/ui-blink/fixes/{fix_id}/apply | apply_blink_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24220 |
| POST | /api/ui-blink/fixes/{fix_id}/rollback | rollback_blink_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24239 |
| GET | /api/ui-blink/issues | get_blink_issues | Bearer | status | — | JSON (untyped dict/list) | backend/server.py:24164 |
| POST | /api/ui-blink/issues/{issue_id}/generate-fix | generate_blink_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24177 |
| POST | /api/ui-blink/report | report_blink_issue | Bearer | — | BlinkIssueReport: file_path*, description* | JSON (untyped dict/list) | backend/ui_blink_fix_agent.py:732 (+1 defs) |
| GET | /api/ui-blink/scan | scan_for_blink_issues | Bearer | target_path | — | JSON (untyped dict/list) | backend/ui_blink_fix_agent.py:283 (+1 defs) |
| POST | /api/ui-blink/scheduled-scan | run_scheduled_blink_scan | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:24407 |
| POST | /api/ui-blink/webhook | handle_blink_webhook | None declared | — | object | JSON (untyped dict/list) | backend/server.py:24369 |
| GET | /api/ui-blink/webhook-logs | get_blink_webhook_logs | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:24390 |

## `/api/universal-fixer` (8)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/universal-fixer/clear | clear_universal_errors | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40332 |
| GET | /api/universal-fixer/dashboard | get_universal_dashboard | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40280 |
| POST | /api/universal-fixer/rollback/{fix_id} | rollback_universal_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40316 |
| POST | /api/universal-fixer/scan | run_universal_scan | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40286 |
| POST | /api/universal-fixer/start-monitoring | start_universal_monitoring | Bearer | interval | — | JSON (untyped dict/list) | backend/server.py:40293 |
| GET | /api/universal-fixer/stats | get_universal_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40339 |
| POST | /api/universal-fixer/stop-monitoring | stop_universal_monitoring | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40309 |
| POST | /api/universal-fixer/verify/{fix_id} | verify_universal_fix | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:40325 |

## `/api/upload-history` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/upload-history | get_upload_history | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:19038 |
| DELETE | /api/upload-history/{upload_id} | delete_upload_history | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:19048 |

## `/api/uploads` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/uploads/fabrics/{filename} | get_fabric_image | None declared | — | — | JSON (untyped dict/list) | backend/server.py:39004 |
| POST | /api/uploads/images | upload_image | Bearer | — | Body_upload_image_api_uploads_images_post: file* | JSON (untyped dict/list) | backend/server.py:17078 |
| POST | /api/uploads/invoice-pdf | upload_invoice_pdf | Bearer | — | Body_upload_invoice_pdf_api_uploads_invoice_pdf_post: file* | JSON (untyped dict/list) | backend/server.py:17133 |
| GET | /api/uploads/invoices/{filename} | get_invoice_pdf | None declared | — | — | JSON (untyped dict/list) | backend/server.py:17159 |

## `/api/users` (14)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/users | list_users | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:3700 (+1 defs) |
| POST | /api/users | create_user | Bearer | — | UserCreate: email*, password*, name*, role, store_ids, permissions | JSON (untyped dict/list) | backend/server.py:3706 (+1 defs) |
| POST | /api/users/backup-codes/generate | generate_user_backup_codes | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:23164 |
| GET | /api/users/backup-codes/status | get_user_backup_codes_status | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:23204 |
| POST | /api/users/bulk-assign-role | bulk_assign_role | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:4092 (+1 defs) |
| PUT | /api/users/me/profile | update_my_profile | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:3645 (+1 defs) |
| GET | /api/users/online | get_online_users | Bearer | — | — | JSON (untyped dict/list) | backend/websocket_manager.py:95 (+3 defs) |
| PUT | /api/users/{user_id} | update_user | Bearer | — | UserUpdate: name, role, store_ids, is_active, permissions, password | JSON (untyped dict/list) | backend/server.py:3835 (+1 defs) |
| GET | /api/users/{user_id} | get_user | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4143 (+1 defs) |
| DELETE | /api/users/{user_id} | delete_user | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4161 (+1 defs) |
| GET | /api/users/{user_id}/audit | get_user_audit_trail | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:4151 |
| GET | /api/users/{user_id}/credentials | get_user_credentials_info | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:3809 |
| PUT | /api/users/{user_id}/permissions | update_user_permissions | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:3894 (+1 defs) |
| POST | /api/users/{user_id}/reset-password | admin_reset_user_password | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:3757 |

## `/api/variants` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/variants | list_variants | Bearer | item_id | — | JSON (untyped dict/list) | backend/server.py:6682 |
| POST | /api/variants | create_variant | Bearer | — | VariantCreate: item_id*, size, color, barcode, mrp, selling_price, purchase_rate, images, active | JSON (untyped dict/list) | backend/server.py:6691 |
| PUT | /api/variants/{variant_id} | update_variant | Bearer | — | VariantCreate: item_id*, size, color, barcode, mrp, selling_price, purchase_rate, images, active | JSON (untyped dict/list) | backend/server.py:6754 |
| DELETE | /api/variants/{variant_id} | delete_variant | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:6767 |

## `/api/virtual-tryon` (5)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/virtual-tryon | virtual_tryon | Bearer | — | Body_virtual_tryon_api_virtual_tryon_post: user_photo*, garment_image_url*, garment_name, garment_type | JSON (untyped dict/list) | backend/server.py:17296 |
| GET | /api/virtual-tryon/history | get_tryon_history | Bearer | limit | — | JSON (untyped dict/list) | backend/server.py:33507 |
| POST | /api/virtual-tryon/process | process_virtual_tryon | Bearer | — | VirtualTryOnRequest: person_image_base64*, garment_image_url, garment_image_base64, garment_name, category | VirtualTryOnResponse | backend/server.py:33430 |
| GET | /api/virtual-tryon/products | get_tryon_products | Bearer | category, limit | — | JSON (untyped dict/list) | backend/server.py:33378 |
| POST | /api/virtual-tryon/simulate | simulate_virtual_tryon | Bearer | — | Body_simulate_virtual_tryon_api_virtual_tryon_simulate_post: clothing_id*, measurements*, size_recommendation | JSON (untyped dict/list) | backend/server.py:38769 |

## `/api/vouchers` (4)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/vouchers | list_vouchers | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12783 |
| POST | /api/vouchers | create_voucher | Bearer | — | server__VoucherCreate__1: code*, voucher_type, value, is_percentage, min_purchase, max_discount, valid_from*, valid_until*, usage_limit, per_customer_limit, description, active … | JSON (untyped dict/list) | backend/server.py:12789 |
| GET | /api/vouchers/validate/{code} | validate_voucher | Bearer | amount | — | JSON (untyped dict/list) | backend/server.py:12805 |
| DELETE | /api/vouchers/{voucher_id} | delete_voucher | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:12851 |

## `/api/webhook` (1)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| POST | /api/webhook/stripe | stripe_webhook | None declared | — | — | JSON (untyped dict/list) | backend/server.py:30963 (+1 defs) |

## `/api/whatsapp` (13)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/whatsapp/config | get_whatsapp_config | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32890 |
| PUT | /api/whatsapp/config | update_whatsapp_config | Bearer | — | WhatsAppConfigUpdate: api_endpoint, api_key, default_campaign_name, is_enabled | JSON (untyped dict/list) | backend/server.py:32897 |
| GET | /api/whatsapp/messages | get_whatsapp_messages | Bearer | customer_id, status, limit, skip | — | JSON (untyped dict/list) | backend/server.py:32963 |
| POST | /api/whatsapp/send | send_whatsapp_message | Bearer | — | WhatsAppMessageCreate: customer_id*, phone_number*, customer_name*, campaign_name*, template_name*, template_params, tags, attributes | JSON (untyped dict/list) | backend/server.py:32920 |
| POST | /api/whatsapp/send-bulk | send_bulk_whatsapp_messages | Bearer | — | BulkMessageCreate: customer_ids*, campaign_name*, template_name*, template_type, message_content | JSON (untyped dict/list) | backend/server.py:32934 |
| GET | /api/whatsapp/stats | get_whatsapp_stats | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32978 |
| GET | /api/whatsapp/templates | get_whatsapp_templates | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32985 |
| POST | /api/whatsapp/templates | create_whatsapp_template | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:32992 |
| POST | /api/whatsapp/test-connection | test_whatsapp_connection | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:32910 |
| GET | /api/whatsapp/triggers | get_whatsapp_triggers | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:33005 |
| POST | /api/whatsapp/triggers | create_whatsapp_trigger | Bearer | — | AutomatedTriggerCreate: name*, trigger_type*, template_name*, campaign_name*, conditions, is_active | JSON (untyped dict/list) | backend/server.py:33012 |
| PUT | /api/whatsapp/triggers/{trigger_id} | update_whatsapp_trigger | Bearer | — | object | JSON (untyped dict/list) | backend/server.py:33025 |
| DELETE | /api/whatsapp/triggers/{trigger_id} | delete_whatsapp_trigger | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:33043 |

## `/api/work-timing` (2)

| Method | Path | Handler | Auth | Query params | Request body | Response (200) | Code location |
|---|---|---|---|---|---|---|---|
| GET | /api/work-timing | get_work_timing | Bearer | — | — | JSON (untyped dict/list) | backend/server.py:9956 |
| POST | /api/work-timing | save_work_timing | Bearer | — | WorkTimingConfig: enable_seasonal_timing, winter_start_time, winter_end_time, summer_start_time, summer_end_time, grace_period_minutes, late_deduction_per_hour | JSON (untyped dict/list) | backend/server.py:9974 |
