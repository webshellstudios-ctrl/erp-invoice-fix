# BijnisBooks ERP: Technical Handoff Package

| | |
|---|---|
| **Prepared** | 2026-12-14 |
| **Prepared from** | Emergent project workspace `/app` (preview pod), the running preview app, the project's Git history, and the build-chat handoff notes |
| **Companion files** (same folder) | `API_REFERENCE.md` (all 1,037 API operations), `DATABASE_COLLECTIONS.md` (all 195 collections), `EXPORT_CHECKLIST.md`, `openapi.json` (raw route table), `db_inventory.txt`, `gen_api.py` / `gen_db.py` (scripts that regenerate the two appendices) |
| **Confidentiality** | This document has no secret values, passwords, connection strings or personal records. Secret names are listed and their values are redacted. |

**How to read the labels**

- **VERIFIED**: I checked this directly during this inspection. Evidence is given.
- **FROM BUILD NOTES**: taken from the earlier build-chat summary or `memory/PRD.md`. It was not re-tested now.
- **ASSUMPTION**: my inference from indirect evidence.
- **RECOMMENDATION**: my advice.
- **UNKNOWN (needs confirmation)**: not available to me. Each one says how to confirm it.

---

## 1. HANDOFF SUMMARY

### 1.1 Identity

| Field | Value | Evidence |
|---|---|---|
| App name | **BijnisBooks** (in-app brand "bijnisbooks"). The API title is "The Brand Mafia POS API". | `backend/server.py:2` and `:374`; login screen |
| Purpose | A multi-tenant retail ERP for Indian SMEs, apparel and fashion retail in particular. It covers POS, inventory, multi-store stock transfers, purchases, sales, GST invoicing, Tally-style double-entry accounting, HR, attendance and payroll, an e-commerce storefront, and many AI and "self-healing" add-ons. | `memory/PRD.md`, `server.py:1-63`, sidebar in `frontend/src/App.js` |
| Owner / client | **UNKNOWN (needs confirmation).** One tenant is named "The Brand Mafia Ware House" (build notes). `README.md` mentions a GitHub account. | Confirm the legal owner and the billing owner of the Emergent account |
| Current status | Active development on Emergent. The preview is up: frontend returned HTTP 200 and `GET /api/health` returned `{"status":"healthy"}` on 2026-12-14 (**VERIFIED**). The build notes say a production deployment exists and has been redeployed several times; **its URL is UNKNOWN**. | curl results during this inspection |
| Preview URL | `https://erp-invoice-fix-1.preview.emergentagent.com` (**VERIFIED**). It changes per Emergent job, so it is not a permanent address. | `frontend/.env` → `REACT_APP_BACKEND_URL` |
| Size | `backend/server.py` has 41,717 lines. 1,037 API operations on 879 paths. 101 frontend page files, 75 of them routed. 195 MongoDB collections in preview. | `wc -l`, `/openapi.json`, `App.js` |

### 1.2 Status by area

| Area | Status | Evidence |
|---|---|---|
| Login, JWT session, RBAC menu filtering | Works in preview (superadmin login used in testing) | Screenshots taken today |
| Purchase Invoice: item dropdown, create invoice, stock increment | **VERIFIED working today** after a fix | UI run: new item selected → "Purchase invoice created successfully! Stock updated." Item stock became 1 (API check) |
| POS thermal print plus A4 PDF invoice (CGST/SGST, MRP) | FROM BUILD NOTES: passed the agent test run | `test_reports/iteration_132.json` (11 passed) |
| RBAC module lists (93 vs 94 vs 92 modules across different sources) | **Partly complete / inconsistent** | Build notes: `RBACPermissionsPage.js` 94, `RBACAdminPage.js` 93, `/api/permission-modules` 93, `MODULE_CATEGORIES` 92 |
| Sales return and exchange stock adjustments | Code changed. **Not verified end to end** | `backend/inventory_service.py` `add_stock` / `deduct_stock` |
| Stock-transfer delete reverses stock | Code changed. **Not verified** | `server.py` stock-transfer delete handlers |
| Attendance sheet shows employees with no store | Code changed. **Not verified in UI** | `server.py` employee list endpoint |
| Forgot-password email | **Broken by design**: no email provider is configured. The API returns the reset link to whoever asks, which is a security hole (see §8) | `server.py:3105-3125` |
| "Request object could not be cloned" error on product add | **Unresolved / unverified** | Build notes; `frontend/public/sw.js` was edited |
| AI features (chat, posters, AI agents, self-healing) | **Unverified**. They depend on the Emergent Universal Key | `EMERGENT_LLM_KEY` usage (23 references) |
| Payments (Stripe, Razorpay) | **Unverified**. The Stripe key looks like a placeholder or test key, and Razorpay keys are not set | §7 |
| Backend automated tests | **Not passing as a suite**: 1,369 tests collected with 3 collection errors. Not run | `pytest --collect-only` output |
| Code lint | 109 blocking lint findings, all pre-existing (duplicate functions, bare `except`, undefined `re`, route shadowing) | Emergent pre-finish lint gate |

### 1.3 The three most important risks or blockers

1. **Personal data is exposed and inside the Git repository (P0, legal and privacy).** **VERIFIED.**
   - **Public files:** `backend/uploads/` is served publicly with no login at `/api/uploads/*` (`server.py`, the `app.mount("/api/uploads", StaticFiles(...))` line just before the CORS middleware). Job applicants' **Aadhaar cards, PAN cards, guardian consent letters and certificates** under `backend/uploads/applications/` return HTTP 200 without a token. I tested one file and checked only the status code, never the content.
   - **Committed to Git:** these files, employee ID documents (`uploads/employees/`), invoice PDFs, 772 product images, and `backup_full_b9b454bf_20260201_032030.json` are all tracked in Git. That backup has 5 user password hashes, customers, employees and payroll.
   - **Download token committed:** `exports/.token` is tracked. It is the token for the full-export download endpoint added on 2026-12-14 (`GET /api/export-download/{filename}`, no login required). That endpoint serves a zip with the `.env` files and a full database dump.
   - **Pushing to GitHub today would copy all of this into the repository.**
2. **Anyone can obtain a super-admin session (P0, security).** **VERIFIED by reading the code. Not exploited.**
   - **Hardcoded signing key:** `JWT_SECRET` is not set anywhere. It is absent from `backend/.env` and from the backend process environment, so tokens are signed with the hardcoded fallback in `server.py:366`, `utils/auth.py:14` and `utils/deps.py:20`. Anyone who reads the source can forge a token for any user.
   - **Open sign-up with any role:** `POST /api/auth/register` (no login) takes a `role` field (`UserCreate.role`, no allow-list) and puts the user in tenant `default`.
   - **Reset link handed to anyone:** `POST /api/auth/forgot-password` (no login) **returns the password-reset URL in the response** when no email provider is configured. That is account takeover for any known email address.
3. **Maintainability (P1).**
   - **One huge file:** almost all logic is in the 41.7k-line `backend/server.py`. It has many duplicate function names (ruff F811), and several "permission module" lists are maintained separately and have drifted.
   - **Self-modifying AI agents:** about 20 "AI auto-fix" agent modules can scan and rewrite source files. Evidence: `*.autofix_backup` files, `backend/runtime_backups/`, `universal_backups/`, and `AI_DEVELOPER_MODE` in `ai_senior_developer.py`.
   - **Disk storage:** uploads are stored on local disk, which is not durable in container hosting.

---

## 2. PRODUCT REQUIREMENTS

### 2.1 Target users and roles

The six built-in roles are defined in `backend/server.py:1274` (`DEFAULT_ROLE_PERMISSIONS`). A per-user `permissions` dict can override them (`UserCreate.permissions`, `server.py:1260`).

| Role | Intended scope (from the code comments and permission maps) |
|---|---|
| `superadmin` | Platform owner. Access to every tenant, plus "god mode" actions (`GOD_MODE_ACTIONS`, `server.py:1474`): reset any password, force logout, freeze, export or purge tenants, impersonate. Sees a separate Super Admin menu. |
| `admin` | Full access within its own tenant. No cross-tenant features. |
| `manager` | Operations: POS, inventory, sales, purchases, attendance, accounting reports. No settings, payroll or user management. |
| `staff` | POS, items, inventory, sales, purchases, customers. Limited reports. |
| `cashier` | POS, invoices, returns, customers, attendance. |
| `viewer` | Read-only (`read_only: True`). |

Personas in `memory/PRD.md`: Store Owner/Superadmin, Store Manager, Sales Staff, Accountant. **The Accountant persona has no dedicated role.**

**Plans.** Subscription plans gate modules: `free`, `basic`, `pro`, `enterprise` (`MODULE_CATEGORIES`, `server.py:1488`; `get_modules_for_plan`, `server.py:1699`; collections `plans_master`, `subscriptions`).

### 2.2 Main problems solved and the value they provide

- **Billing:** one system for retail billing (POS with barcode and thermal print), GST-compliant invoicing (CGST/SGST/IGST split, HSN, GST slabs), and inventory across several stores and a central warehouse.
- **Accounting:** Tally-style double-entry posting from sales, purchases, receipts and payments into party ledgers (`server.py:565-1240`, collections `central_ledger`, `ledgers`, `ledger_transactions`, `debtor_*`, `creditor_*`).
- **HR:** employees, agreements, document verification, attendance (daily, monthly sheet, face and barcode based), payroll, loans and ratings.
- **Selling online:** a public storefront and catalogue per tenant (`/store/:tenantSlug`, `/catalogue`).

### 2.3 Feature areas and workflows (from the sidebar and router)

The full page list is in §3. These are the key workflows.

| Workflow | Path through the app | Backend |
|---|---|---|
| POS sale | Point of Sale → add items (scan or search) → customer → discounts, vouchers, loyalty → pay → Print (thermal) or PDF (A4) | `/api/sales`, `/api/pos/*`, `inventory_service.process_sale`, `process_sale_accounting` |
| Purchase | Purchases → New Purchase → supplier and store → Add Item → product dropdown → qty, rate, GST → Create Invoice. Stock goes up and the creditor ledger is posted | `/api/purchase-invoices`, `process_purchase_accounting`, `POST /api/items/{id}/default-variant` (added 2026-12-14) |
| Stock transfer | Stock Transfers → create (from store to store) → Stock Receiver accepts. Deleting a transfer should reverse stock (unverified) | `/api/stock-transfers/*`, `/api/stock-receiver/*` |
| Returns and exchange | Returns → pick sale → return items or exchange → stock and debtor adjustments | `/api/sales-returns/*`, `inventory_service.process_return` |
| Attendance and payroll | Daily Attendance / Face Attendance / Attendance Sheet → Payroll / Salary Calculator | `/api/attendance`, `/api/face-attendance/*`, `/api/payroll`, `/api/salary-calculator` |
| Online store | E-commerce (Items page in online mode) → public `/store/<slug>` → cart → checkout (Stripe) | `/api/storefront/*`, `/api/public/*`, `/api/webhook/stripe`, `/api/storefront/webhook/stripe` |
| Users and RBAC | User Management / RBAC Permissions / RBAC Admin Panel | `/api/users/*`, `/api/rbac/*`, `/api/permission-modules` |

### 2.4 Business rules, permissions and edge cases (VERIFIED in code unless marked)

- **Tenant isolation:** isolation uses a `tenant_id` field on documents, taken from the user (`get_tenant_id`, `server.py:2612`). If the user has no tenant the default is `"default"`. **RISK:** isolation depends on every query including `tenant_id`. There is no database-level enforcement.
- **First registered user:** the very first user becomes `admin` of a new tenant. Every later self-registered user joins tenant `default` with the role they request (`server.py:2957-2975`).
- **Stock:** the single source of truth for stock is `central_stock`, written through `InventoryService` (`inventory_service.py`). Items have **variants** (size and colour). Purchases, sales and transfers work on `variant_id`. An item with no variant gets a default variant when it is first chosen in a purchase (2026-12-14 fix).
- **GST:** CGST+SGST for intra-state sales and IGST for inter-state. Prices can be exclusive or inclusive of GST (purchase form). The default GST rate was set centrally to 5% (FROM BUILD NOTES).
- **Soft delete:** items use `is_deleted`. There is a recycle bin (`recycle_bin` collection), and a background job auto-deletes old recycle-bin entries (`background_jobs.py`, started in `server.py:482-488`). **The retention period is UNKNOWN** (see `background_jobs.py`).
- **Edge cases already found:** variants left behind after their item is deleted showed up as "Item - xxxx" in the purchase dropdown (fixed in the UI on 2026-12-14; the orphan records are still in the DB). Employees with an empty `store_id` were hidden from store-filtered attendance (code fix, unverified).

### 2.5 Out of scope or undecided (needs client decision)

- **Email:** real email delivery for password reset. The code has optional SendGrid and Resend paths (`SENDGRID_API_KEY`, `RESEND_API_KEY`), but neither is configured.
- **WhatsApp:** AiSensy is referenced (`https://backend.aisensy.com` in code; listed as a backlog item in the build notes). Its status is UNKNOWN.
- **Other backlog items:** item-wise GST by HSN, store subdomains, Purchase Orders visibility for non-superadmins (FROM BUILD NOTES backlog).
- **AI agents:** whether the AI "self-healing / auto-fix / AI developer" agents should stay at all. The code comments say the user asked for some of them to be disabled (`server.py:331-351`).

---

## 3. APP WALKTHROUGH

### 3.1 Navigation model (VERIFIED)

- **Main app:** it is not URL-routed. After login, `App.js` keeps a `currentPage` state (`App.js:1202`), and the sidebar (`Sidebar`, `App.js:682`) sets it. Pages load lazily (84 `lazy()` imports). This means **the address bar does not change between pages, and there are no deep links**.
- **URL-routed screens:**
  - `/store/:tenantSlug`, `/store/:tenantSlug/*` and `/store/:tenantSlug/order-success` show `StorefrontPage`.
  - `/shop` and `/shop/*` are the shop routes.
  - `/catalogue` and `/catalog` show `PublicCatalogue`.
  - The reset-password page is `ResetPasswordPage`, detected from the URL (`App.js:54-67`, `:584`, `:1226-1235`).
- **Menus:** superadmins get `superAdminMenuItems`. Everyone else gets `allMenuItems`, filtered by `filterNavItems` in `frontend/src/contexts/PermissionContext.js` (`App.js:914-917`).

### 3.2 Screens (page id → component file in `frontend/src/pages/`)

| Group | Page id → Component | Purpose |
|---|---|---|
| Super Admin | `superadmin-dashboard`→SuperAdminDashboard, `rbac-admin`→RBACAdminPage, `security-dashboard`→SecurityDashboard, `market-analytics`, `subscriptions` | Platform-wide tenants, plans, RBAC, security |
| Dashboard | `dashboard`→DashboardPage, `analytics`→AnalyticsDashboardPage | KPIs and quick actions |
| Inventory | `pos`→POSPage, `items`→ItemsPage, `smart-scanner`→SmartScannerPage, `inventory`→InventoryPage, `transfers`→StockTransfersPage, `stock-receiver`→StockReceiverPage, `upload-history`→UploadHistoryPage, `stock-audit`→StockAuditTrailPage | Products, variants, stock, transfers, barcode scanning |
| Sales | `sales`→SalesPage, `sales-dashboard`, `quotations`, `sales-orders`, `order-history`, `virtual-tryon`→VirtualTrialRoomPage, `fabric-catalogue`, `sales-invoices`→InvoicesPage, `sales-delivery`, `sales-returns`, `sales-reports`, `crm`, `customer-import` | Sales cycle and CRM |
| Purchase | `purchases`→PurchaseInvoicesPage, `purchase-orders`, `purchase-returns`, `purchase-reports` | Procurement |
| Parties | `customers`, `customer-ledger`, `suppliers`, `supplier-ledger` | Party masters and ledgers |
| Offers | `vouchers`, `discounts`→DiscountManagementPage, `loyalty`→LoyaltyProgramPage | Discounts, BOGO, tiered offers, loyalty |
| Stores | `stores`, `ecommerce` (renders ItemsPage) | Store master, online store |
| HR | `employees`, `employment-agreements`, `document-verification`, `task-management`, `centralized-attendance`, `daily-attendance`, `face-attendance`, `barcode-attendance`, `attendance-sheet`→MonthlyAttendanceSheet, `attendance`, `employee-ratings`, `payroll`, `salary-calculator`→PayrollCalculatorPage, `employee-loans`, `printing-lab` | HR, attendance, payroll, ID cards |
| Finance | `accounting-reports`, `central-accounting`, `ledger-management`, `voucher-entry`, `accounting-books`, `gst-reports`, `gst-master`, `gst-automation`, `expenditure`, `ledger` | Accounting and GST |
| Settings | `users`→UserManagementPage, `rbac-permissions`, `invoice-settings`, `security-settings`, `backup-restore`, `recycle-bin`, `billing`, `settings`, `keyboard-shortcuts`, `connect-hub`, `training`, `auto-poster` | Administration |

- **Page files that no route renders:** `AIAgentPage`, `AIAgentsDashboard`, `AIDashboardPage`, `AIDevStudio`, `AIDeveloperPage`, `AgentCollaboration`, `AgentControlCenter`, `AutoHealDashboard`, `EcommercePage`, `EmbeddedAIAssistant`, `EmployeeProfilePage`, `ErrorAutoFixAgent`, `ErrorMonitoringDashboard`, `PerformanceAgent`, `SalesPricingPage`, `TallyLedgerCreation`, `UIBlinkFixAgent`, `VirtualTryOnPage`. They are either dead code or used indirectly (**verify**).
- **Sidebar entries with no case in `renderPage`:** `market-analytics`, `subscriptions` and `trial-balance` appear in the sidebar but have no `case` in `renderPage`. Their behaviour is **UNKNOWN**; click each to confirm.

### 3.3 Forms, validation and UI states

- **Components:** forms use shadcn/Radix components (`frontend/src/components/ui/`), and toasts use `sonner`.
- **Validation:** mostly in the handlers (for example, the purchase form requires supplier, store and at least one item). `react-hook-form` and `zod` are dependencies, but **how widely they are used is UNKNOWN**.
- **Empty states seen:** the Purchase Invoices list shows "Active (0)". The purchase line dropdown now shows "No products found. Click + to add one."
- **Loading:** pages keep a `loading` state and use lazy-load suspense.
- **Errors:** errors appear as toasts. The backend returns `{"detail": "..."}` and a global handler turns unhandled exceptions into HTTP 500 with the exception text (`server.py:502-515`). **That leaks internals.**
- **Offline and PWA:** `frontend/public/sw.js` (service worker), `manifest.json`, `idb` and `workbox-window`. There are "Never synced / Sync Now" banners. **How the offline sync behaves is unverified.**

### 3.4 Preview and production differences

- **Preview:** runs under supervisor on the Emergent pod with hot reload. Uses the local MongoDB (`DB_NAME` = `test_database`).
- **Production:** an Emergent deployment, with its own database and secrets (Emergent stores live values separately). **The production URL, database and data volume are UNKNOWN.** Confirm in the Emergent dashboard under Deployments.
- **Uploaded files:** on local disk (`backend/uploads`, `/app/uploads`), so they are not shared between preview and production and **may not survive redeploys**. The lint warnings call this "ephemeral upload storage".

---

## 4. TECHNICAL ARCHITECTURE

### 4.1 Stack inventory (VERIFIED from files)

| Layer | Technology / version | Evidence |
|---|---|---|
| Frontend framework | React `^19.0.0`, react-dom `^19.0.0` | `frontend/package.json` |
| Build tool | Create React App `react-scripts 5.0.1` via CRACO `^7.1.0`. Scripts: `craco start`, `craco build`, `craco test` | `frontend/package.json`, `frontend/craco.config.js` |
| Language | JavaScript (JSX). `jsconfig.json` has the path alias. There are a few `.tsx` UI files (for example `sonner.tsx`) | `frontend/jsconfig.json` |
| Styling and UI | Tailwind CSS `^3.4.17`, tailwindcss-animate, shadcn/ui (`components.json`), Radix UI primitives, lucide-react `^0.507.0`, next-themes, class-variance-authority | `package.json`, `tailwind.config.js` |
| Routing | react-router-dom `^7.5.1` (public routes only) plus state-based page switching | `App.js` |
| HTTP client | `fetch` wrapper `api()` in `App.js` (around lines 345-420); axios `^1.8.4` also installed | `App.js` |
| Documents and printing | jspdf `^4.0.0`, jspdf-autotable `^5.0.7`, html2canvas, html-to-image, react-to-print, react-thermal-printer `^0.22.0`. The central PDF generator is `src/utils/invoicePdfGenerator.js` | `package.json` |
| Barcodes and QR | jsbarcode, react-barcode, html5-qrcode, qrcode.react | `package.json` |
| Charts | recharts `^3.7.0` | `package.json` |
| Camera and pose | @mediapipe/pose, camera_utils, drawing_utils (virtual try-on) | `package.json` |
| Offline | idb `^8.0.3`, workbox-window `^7.4.0`, `public/sw.js` | `package.json`, `public/` |
| Dev plugins | Emergent "visual-edits" and "health-check" CRACO plugins (dev only) | `frontend/plugins/`, `craco.config.js:15-32` |
| Package manager (frontend) | Yarn `1.22.22` (`packageManager` field). Lockfile `frontend/yarn.lock` | `package.json` |
| Node runtime | The pod has Node `v24.19.0`, but `Dockerfile.frontend` uses `node:18-alpine`. **The required version is UNKNOWN** (there is no `engines` field). Test both. | `node -v`, `deployment/aws/Dockerfile.frontend` |
| Backend framework | FastAPI `0.110.1`, Starlette `0.37.2`, Uvicorn `0.25.0`, Pydantic `2.12.5` | `backend/requirements.txt` (172 pinned lines) |
| Backend language / runtime | Python 3.11 (pod `3.11.18`; Dockerfile `python:3.11-slim`) | `python3 --version`, `Dockerfile.backend` |
| Server entry point | `backend/server.py` → `app = FastAPI(...)` (line 374). Run with `uvicorn server:app --host 0.0.0.0 --port 8001` | `Dockerfile.backend` CMD |
| Database | MongoDB through Motor `3.3.1` (async) and PyMongo `4.5.0`. No ORM; raw dicts with Pydantic request models | `server.py:194-197` |
| Auth | Custom JWT (HS256, 24 h, `python-jose 3.5.0`; `PyJWT 2.10.1` is also used in `utils/`). bcrypt `4.1.3` password hashes. HTTP Bearer header. Optional TOTP 2FA (`pyotp 2.9.0`) and backup codes (`backup_codes` collection) | `server.py:365-368, 2491-2613` |
| PDF and Excel (server) | reportlab `4.4.9`, openpyxl `3.1.5`, pandas `2.3.3`, python-barcode (import `barcode`), Pillow, qrcode | `requirements.txt`, imports |
| AI | `emergentintegrations 0.1.0` (LLM chat, OpenAI image generation, Gemini), used with `EMERGENT_LLM_KEY` in about 24 modules | imports in `ai_agent_system.py`, `poster_system.py` and others |
| Payments | `emergentintegrations.payments.stripe.checkout.StripeCheckout` (`server.py:30505`), the official `stripe 14.1.0` SDK (`server.py:33982+`), and Razorpay (imported inside try/except, `server.py:17558`; **not in requirements.txt**) | code |
| Face recognition | DeepFace (optional; `face_attendance_deepface.is_deepface_available()`; **not in requirements.txt**), opencv-python-headless | `server.py:353-356` |
| Google | google-api-python-client, google-auth-oauthlib (Google Business Profile reviews, `server.py:22548-22920`) | code |
| Other | boto3 `1.42.29` (installed; **its usage is UNKNOWN**), httpx, aiohttp, requests | `requirements.txt` |
| Background work | In-process asyncio tasks: the recycle-bin auto-delete job and the blog scheduler (`background_jobs.py`, started at `server.py:482-488`), plus on-demand monitoring loops (AI developer, performance agent, continuous monitor). **No external queue, Celery or Redis.** No Emergent cron file (`.emergent/crons.yml` absent). | code |
| Real-time | WebSockets `@app.websocket("/ws/{user_id}")` (`server.py:40349`) and `/api/ws/autonomous/stream` (`server.py:28227`); `websocket_manager.py` | code |
| Caching | No server cache layer. The frontend caches in memory per page (for example `CACHE_TTL` 30 s in `PurchaseInvoicesPage.js`). Exchange rates are cached daily in Mongo | code |
| File storage | **Local filesystem**: `backend/uploads/{images,applications,fabrics}` and `/app/uploads/{employees,invoices}`. `backend/uploads` is publicly mounted at `/api/uploads` | `server.py` (StaticFiles mount near the end), lines 371, 9407, 17145 |
| API style | REST/JSON under `/api`. FastAPI auto-generates OpenAPI at `/openapi.json` and docs at `/docs` (**publicly reachable in preview; restrict in production**) | `openapi.json` |
| Hosting (current) | Emergent (Kubernetes pod with supervisor; ingress sends `/api/*` to port 8001 and everything else to port 3000) | Emergent environment |
| Alternative IaC (unverified) | AWS ECS/Fargate, ALB, CloudWatch and Docker Compose files in `deployment/aws/` and `aws/`; nginx config | **Never confirmed used** |

### 4.2 How frontend and backend communicate

- **Calls:** the browser calls `${process.env.REACT_APP_BACKEND_URL}/api/...` (92 references), sending `Authorization: Bearer <token>`. The token is stored in browser `localStorage` under the key `token`. Impersonation also keeps `originalToken` and `originalUser` there (VERIFIED, `App.js`). Any XSS bug would expose tokens.
- **CORS:** `allow_origins=["*"]` with `allow_credentials=True` (`server.py`, CORS middleware near the end of the file). **The `CORS_ORIGINS` env var exists but is ignored.**

### 4.3 Architecture diagram

```mermaid
flowchart LR
  U[Browser: React SPA<br/>staff and admins] -->|HTTPS /api/* Bearer JWT| ING[Ingress]
  C[Public shoppers<br/>/store/:slug /catalogue] -->|HTTPS| ING
  ING -->|/| FE[Frontend: CRA dev server :3000<br/>or static build]
  ING -->|/api| BE[FastAPI backend :8001<br/>server.py monolith + routes/*]
  BE --> DB[(MongoDB<br/>DB_NAME)]
  BE --> FS[[Local disk<br/>backend/uploads + /app/uploads<br/>served at /api/uploads]]
  BE --> BG[In-process asyncio jobs<br/>recycle-bin cleanup, blog scheduler,<br/>AI monitors]
  BE -->|EMERGENT_LLM_KEY| LLM[Emergent LLM proxy<br/>OpenAI / Gemini / Claude]
  BE -->|STRIPE_API_KEY| STRIPE[Stripe Checkout]
  STRIPE -->|webhook /api/webhook/stripe<br/>/api/storefront/webhook/stripe| BE
  BE -.optional.-> RZP[Razorpay]
  BE -.optional.-> MAIL[SendGrid / Resend]
  BE -.optional.-> GOOG[Google Business Profile OAuth]
  BE -.optional.-> WA[AiSensy WhatsApp]
  BE -.optional.-> DAILY[Daily.co video - training]
  BE --> FX[exchangerate-api.com]
  BE -.-> GST[GSTIN lookup APIs]
```

---

## 5. SOURCE CODE MAP

### 5.1 Repository

| Item | Value |
|---|---|
| Local Git | `/app/.git`, branch `main`, **4 commits only** (Emergent squashes history). Latest commit at inspection: `21f5f75` "Auto-generated changes", 2026-12-14 15:08 UTC. Emergent auto-commits, so a newer commit will exist after this document is saved. Check with `git log -1`. |
| Remote | **None configured** (`git remote -v` is empty) |
| Possible GitHub repo | `README.md` has the text `git remote set-url origin https://github.com/Mmahinbhat/client-project.git`. **UNKNOWN** whether this is the client's repo or current. Confirm with the owner. |
| Tracked files | 1,625 files, about **1.3 GB** (mostly committed product images) |

### 5.2 Top-level layout

| Path | What it is |
|---|---|
| `backend/server.py` | **The application.** 41,717 lines: models, RBAC, accounting engine, about 1,000 routes, startup jobs |
| `backend/routes/*.py` | Modular routers. **Mounted:** `ledger`, `purchase_orders`, `quotations`, `sales_orders`, `stock`, `reports`, `hr`, `settings`, `accounting_reports`, `gst_reports` (`server.py`, end of file). **Not mounted (they look like placeholders or duplicates):** `auth`, `users`, `items`, `inventory`, `employees`, `customers`, `ecommerce`, `chat`, `salary`, `superadmin`, `recycle_bin`, `face_attendance`, `fabric_catalogue`. Verify before deleting. |
| `backend/inventory_service.py` | Stock engine (`add_stock`, `deduct_stock`, `process_sale`, `process_return`). The single source of truth for stock |
| `backend/background_jobs.py` | Recycle-bin auto-delete and blog scheduler |
| `backend/subscription_system.py`, `training_system.py`, `poster_system.py`, `whatsapp_system.py`, `gst_automation.py`, `sales_reports.py`, `task_management.py`, `customer_import_system.py`, `print_service.py`, `backup_security.py`, `face_attendance_*.py`, `websocket_manager.py` | Feature subsystems imported by `server.py` |
| `backend/*agent*.py`, `self_healing_*`, `autonomous_*`, `ai_*`, `error_*`, `universal_error_fixer.py`, `syntax_autofix_agent.py`, `runtime_autofix_agent.py`, `ui_blink_fix_agent.py`, `performance_agent.py` | AI and "self-healing" agents. Several can **modify source files**. High risk; recommend removing or disabling (see §12) |
| `backend/utils/auth.py`, `utils/deps.py`, `backend/src/**` | A partial refactor scaffold (settings, controllers). Mostly unused by `server.py` (**verify**) |
| `backend/models/schemas.py` | Shared Pydantic schemas (partial) |
| `backend/tests/` | 90 pytest files, 1,369 tests (agent-generated; most call the live preview URL over HTTP) |
| `backend/uploads/`, `uploads/` | **User uploads (personal data). They should not be in Git.** |
| `backend/server.py.backup_*`, `rollback_backups/`, `runtime_backups/`, `universal_backups/` | Generated backups. Delete from the repository |
| `frontend/src/App.js` | Shell, auth, API helper, sidebar, page switch (1,684 lines) |
| `frontend/src/pages/` | 101 page files (largest: SuperAdminDashboard 3,796 lines, POSPage 2,794, ItemsPage 2,432) |
| `frontend/src/components/`, `contexts/` (`PermissionContext.js`), `hooks/`, `utils/` (`invoicePdfGenerator.js`), `lib/` | Shared UI and logic |
| `frontend/src/App.js.code_split_backup.*` (15 files), `*.autofix_backup`, `*.perf_backup`, `POSPage.js.bak` | Generated backups. Delete |
| `frontend/public/sw.js` | Service worker |
| `deployment/aws/`, `aws/`, `docs/` | AWS deployment guide, Dockerfiles, compose files, ECS JSON, nginx; architecture and RBAC API docs. **Unverified** |
| `memory/PRD.md`, `memory/CHANGELOG.md` | Build-time product notes |
| `test_reports/` | Agent test reports (`iteration_*.json`, up to 132) |
| `backup_full_b9b454bf_20260201_032030.json` | **A tenant data backup with personal data and password hashes. Remove from Git.** |
| `exports/` | Export zips (ignored by Git) and `.token` (**tracked; remove**) |
| `handoff/` | This package |
| `BILINKING`, `FULL`, `IN`, `PROVIDE`, `USER`, `creat`, `item`, `plan`, `yes` | Empty stray files at the root. Delete |
| `package.json` (root), `yarn.lock` (root), `node_modules/` (root) | Stray root package with only `qrcode.react`. Probably unnecessary |
| `.emergent/` | Emergent platform metadata (job id, cron watcher). Not needed outside Emergent |

### 5.3 Entry points, routes, models, configuration

- **Backend entry:** `backend/server.py:374` (`app`). Routers are mounted at the end of the file. Static uploads are mounted at `/api/uploads`.
- **Routes:** see `API_REFERENCE.md` (generated from the live route table, with the file and line of each handler).
- **Models:** Pydantic request models are defined inline in `server.py` (for example `UserCreate:1254`, `LoginRequest:1250`, `Token:1245`, `VariantCreate`) and in `models/schemas.py`.
- **Config:** `backend/.env`, `frontend/.env` (names in §7), `frontend/craco.config.js`, `tailwind.config.js`, `components.json`.

### 5.4 Build and run commands (from the project files)

```bash
# Backend (Python 3.11)
cd backend
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt   # emergentintegrations comes from Emergent's package index (see §13)
uvicorn server:app --host 0.0.0.0 --port 8001 --reload

# Frontend (Yarn 1.22)
cd frontend
yarn install
yarn start        # dev (craco start), port 3000
yarn build        # production build into frontend/build
```

The Docker equivalents are in `deployment/aws/Dockerfile.backend` (uvicorn, 2 workers) and `Dockerfile.frontend` (yarn build, then nginx). **These were not built or run during this inspection.**

---

## 6. DATABASE AND DATA

- **Type:** MongoDB. The connection comes from `MONGO_URL`, and the database name from `DB_NAME` (`server.py:194-197`). The preview `DB_NAME` value is `test_database`. The preview Mongo runs locally on the pod. **The production database host and name are UNKNOWN** (Emergent-managed; check the Emergent Deployment → Database tab).
- **Collections:** 195 in preview, of which about 150 have documents. The full table, with counts, tenant counts, indexes, field names and a sensitivity flag, is in `DATABASE_COLLECTIONS.md`.
- **IDs:** documents use a string UUID `id` field. Mongo `_id` is excluded from responses (`{"_id": 0}` projections). Relationships are by convention, with no foreign keys.

### 6.1 Core relationships

```
tenants 1─* users (tenant_id)          users.role / users.permissions → RBAC
tenants 1─* stores
items 1─* variants (variants.item_id)  variants 1─* central_stock (variant_id, warehouse_id/store) ← stock truth
stock_movements / stock_movement_audit → item_id, variant_id, reference_id
sales → customers (customer_id), stores (store_id); sales_returns → sales
purchase_invoices → suppliers (supplier_id), stores, line items(variant_id,item_id)
stock_transfers → from/to store, line items(variant_id)
customers.ledger_id / suppliers.ledger_id → ledgers 1─* ledger_transactions
central_ledger, debtor_ledger/debtor_transactions, creditor_ledger/creditor_transactions ← posted by accounting engine
employees → stores (store_id), attendance, payroll, salary_structures, employee_loans, employment_agreements
subscriptions → plans_master/subscription_plans; payments/payment_transactions
```

### 6.2 Important indexes (VERIFIED)

- `users`: `id` (unique), `email` (unique)
- `central_stock`: `(tenant_id, item_id, variant_id, warehouse_id)` (unique)
- `sales`: `id` (unique), `invoice_number`
- `customers`, `products`, `stores`, `subscriptions`, `plans_master`: `id` (unique)
- Most other collections have tenant-scoped compound indexes (full list in the appendix)
- Indexes are created by code at startup (`create_index` calls). **There are no migration scripts or versioning.**

### 6.3 Sensitive data (field-name evidence only; no records copied)

| Category | Where it is |
|---|---|
| Credentials | `users.password` (bcrypt), `backup_codes`, `password_resets` (holds reset URLs), `user_sessions`, `api_keys`, `social_accounts` (OAuth tokens), `whatsapp_config` (provider keys) |
| Government IDs | Aadhaar, PAN and guardian consent documents (files under `uploads/` and `backend/uploads/applications/`; metadata in `employment_applications`, `employee_files`, `application_documents`) |
| Biometric | `face_registrations` (face attendance) |
| Body data | `body_measurements` (virtual try-on and stitching) |
| Personal and contact data | `customers`, `employees`, `suppliers`, `business_customers` |
| Financial | `payroll`, `salary_structures`, `employee_loans`, ledgers, GSTINs |
| Logs | `login_history` (3,815 rows), security logs |

**Treat the database as containing real personal data.** Whether the preview data is real or test data is UNKNOWN; it contains 22 users across 5 tenants.

### 6.4 Sample vs production data

- **Preview DB:** has a mix of agent test data (for example items "TEST NOVARIANT SHIRT", "UI TEST KURTA", "UI TEST SAREE", "UI TEST DUPATTA" and invoice PUR-000001, all created on 2026-12-14 during testing) and possibly real tenant data. **Production data was not inspected.**
- **Large operational collections:** `health_metrics` (31,872), `agent_status_history` (17,122), `user_sessions` (4,228), `error_*` and others. These are telemetry from the AI agents and can be dropped in a rebuild.

### 6.5 Retention, deletion and migration (VERIFIED where stated)

- **Soft delete:** `is_deleted` plus a recycle bin, and a background auto-delete job (period UNKNOWN; see `background_jobs.py`).
- **Backups:** built-in backup and restore (`/api/backups/*`, collections `backups`, `backup_data`). Backups are encrypted with `BACKUP_ENCRYPTION_KEY`. **That key is not set, so a random key is generated on every process start** (`backup_security.py:59`). Encrypted backups therefore probably **cannot be decrypted after a restart**. Needs confirmation.
- **No GDPR/DPDP-style data export or erasure flow** was found, other than superadmin "purge tenant".

### 6.6 Export steps

| What | How |
|---|---|
| Preview DB | `mongodump --uri="$MONGO_URL" --db="$DB_NAME" --out=./dump`. Done on 2026-12-14 into `/app/exports/erp_full_export.zip` (23 MB). |
| Production DB | The owner downloads it from the Emergent deployment's Database / Mongo viewer (collection by collection as JSON), or asks Emergent support for a full dump. **Not done.** |
| Restore | `mongorestore --uri="<new MONGO_URL>" ./dump`. Indexes are recreated automatically on the first backend startup. |
| Gaps | Production data; uploaded files in production (local disk on the production pod); secrets stored only in the Emergent Secrets panel. |

---

## 7. INTEGRATIONS AND CONFIGURATION

### 7.1 Environment variables (values redacted)

| Name | File / where read | Purpose | Required? | Set in preview? |
|---|---|---|---|---|
| `MONGO_URL` | `backend/.env`; `server.py:195` | MongoDB connection string | **Required** | Yes |
| `DB_NAME` | `backend/.env`; `server.py:197` | Database name | **Required** | Yes |
| `CORS_ORIGINS` | `backend/.env` | Intended allowed origins. **Currently ignored** (code hardcodes `*`) | Should be required | Yes |
| `EMERGENT_LLM_KEY` | `backend/.env`; 23 references | Emergent Universal LLM key for every AI feature. **Only works through Emergent's proxy and `emergentintegrations`** | Required for AI features | Yes |
| `STRIPE_API_KEY` | `backend/.env`; `server.py:30806`, `:33982` | Stripe secret key. The preview value **looks like a 16-character Emergent test placeholder** (ASSUMPTION) | Required for payments | Yes (test?) |
| `STRIPE_WEBHOOK_SECRET` | `server.py:34535` | Verifies Stripe webhooks. **If missing, signature checks are skipped** | **Must be required** | **No** |
| `JWT_SECRET` | `server.py:366`, `utils/auth.py:14`, `utils/deps.py:20`, `src/config/settings.py:32` | Signs login tokens. **Falls back to a hardcoded string** | **Must be required** | **No** |
| `BACKUP_ENCRYPTION_KEY` | `backup_security.py:59` | Encrypts backups. Random per start if missing | Should be required | No |
| `FRONTEND_URL` | `server.py:3026` | Base URL for password-reset links | Recommended | No |
| `SENDGRID_API_KEY` / `RESEND_API_KEY` | `server.py:~3043/3082` | Optional email providers for reset emails | Optional (one needed for email) | No |
| `RAZORPAY_KEY_ID` / `RAZORPAY_KEY_SECRET` | `server.py:17559-17560` | Razorpay orders | Optional | No |
| `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` | `server.py:22548+` | Google Business Profile OAuth | Optional | No |
| `DAILY_API_KEY` | `server.py:207` | Daily.co video for Training Center | Optional | No |
| `EMERGENT_API_KEY` | 2 references | Legacy name for the Emergent key (**verify**) | Optional | No |
| `AI_DEVELOPER_MODE` | `ai_senior_developer.py:109` | `monitor_only` stops the AI developer from changing code | **Set to `monitor_only` in production** | No |
| `ENVIRONMENT`, `DEBUG` | `src/config/settings.py` | Scaffold settings | Optional | No |
| `REACT_APP_BACKEND_URL` | `frontend/.env`; 92 references | Backend base URL baked into the frontend build | **Required** | Yes |
| `REACT_APP_RAZORPAY_KEY_ID` | 27 references in the frontend | Razorpay public key | Optional | Not in `frontend/.env` |
| `WDS_SOCKET_PORT`, `ENABLE_HEALTH_CHECK` | `frontend/.env` | Dev-server and Emergent plugin settings | Dev only | Yes |

**Where values live:**

- **Preview values** are in `backend/.env` and `frontend/.env` on the pod (Git-ignored by `*.env`). They are also inside the 2026-12-14 export zip.
- **Production values** are in the Emergent dashboard (Deployment → Secrets / Environment). The owner must retrieve them there.
- **Hardcoded preview URL:** `https://erp-invoice-fix-1.preview.emergentagent.com` appears in `backend/server.py` and about 10 test files. Replace it with configuration.

### 7.2 External services

| Service | Used for | Account owner | Status |
|---|---|---|---|
| Emergent platform | Hosting (preview and production), managed MongoDB, Universal LLM key, Stripe test key, GitHub save | Emergent account holder (**UNKNOWN**) | Active |
| Emergent LLM proxy → OpenAI / Gemini / Claude | AI chat, AI agents, poster images, invoice scanner, customer import | Emergent (billing from the Universal Key balance) | Not verified today |
| Stripe | Subscription billing and storefront checkout; webhooks at `POST /api/webhook/stripe` and `POST /api/storefront/webhook/stripe` | **UNKNOWN** | Not verified |
| Razorpay | Optional orders (`server.py:17555+`) | UNKNOWN | Not configured |
| SendGrid / Resend | Optional password-reset email | UNKNOWN | Not configured. Reset email does not work |
| Google Business Profile APIs | Reviews and business info (OAuth) | UNKNOWN | Not configured |
| AiSensy (WhatsApp) | WhatsApp messaging (`whatsapp_system.py`; API `backend.aisensy.com`); per-tenant config in `whatsapp_config` | UNKNOWN | UNKNOWN |
| Facebook Graph | Social posting (`poster_system.py`) | UNKNOWN | UNKNOWN |
| Daily.co | Training video rooms | UNKNOWN | Not configured |
| exchangerate-api.com | Currency rates (free, no key) | n/a | Used |
| GSTIN lookup (`api.gstsearch.co.in`, `sheet.gstincheck.co.in`, `api.indiainfocorp.com`) | GSTIN validation | UNKNOWN (keys?) | UNKNOWN |
| Domain `bijnisbooks.com` | Referenced in code | **UNKNOWN** registrar and DNS owner | UNKNOWN |

**Webhooks and callbacks to reconfigure when moving:**

- the Stripe webhook endpoint URL(s) above;
- the Google OAuth redirect URI (built in `server.py` around lines 22560-22640; **check the exact URI**);
- `POST /api/ui-blink/webhook` (internal agent).

**Analytics and maps:** none found (**UNKNOWN**; search `index.html` for tags).

---

## 8. AUTHENTICATION, AUTHORIZATION, AND SECURITY

**This app has not been independently security-reviewed. Do not treat it as secure.**

### 8.1 Login and authorization (VERIFIED)

- **Login:** email and password (`POST /api/auth/login`), checked with bcrypt.
  - Backup-code login (`/api/auth/recover-with-backup-code`).
  - Optional TOTP 2FA (`pyotp`).
  - Login history and session records.
- **Token:** a JWT HS256 with a 24-hour expiry (`server.py:367-368`). There is no refresh-token rotation (ASSUMPTION; verify).
- **Authorization on routes:**
  - `get_current_user` (`server.py:2582`) runs on 979 of 1,037 operations.
  - `require_permission("<module>")` (`server.py:2568`) checks role permissions plus user overrides.
  - `require_superadmin` (`server.py:23003`) guards superadmin routes.
  - Tenant scoping is by `tenant_id` in each query.
- **Routes with no declared auth:** 58 (listed in `API_REFERENCE.md`). These include auth endpoints, the public storefront and catalogue, currency, billing plans, size charts, Stripe webhooks, `/api/uploads/*` and `/api/export-download/*`. The `/api/ledger/*` routes check auth inside the handler (VERIFIED: they return 403 without a token).

### 8.2 Findings that need action (code evidence; none exploited)

| # | Finding | Evidence | Severity |
|---|---|---|---|
| S1 | JWT signed with a hardcoded fallback secret because `JWT_SECRET` is unset, so tokens can be forged | `server.py:366`; `JWT_SECRET` absent from `.env` and the process environment | **Critical** |
| S2 | Public sign-up accepts any `role` (it could be `superadmin`) and joins tenant `default` | `server.py:2957-2975`, `UserCreate.role` | **Critical** |
| S3 | Forgot-password returns the reset URL in the API response when no email is configured, so anyone with an email address can take over that account | `server.py:3105-3125` | **Critical** |
| S4 | `/api/uploads/*` serves `backend/uploads` without auth, including job applicants' Aadhaar and PAN documents | Static mount; HTTP 200 test | **Critical (privacy)** |
| S5 | Personal-data files, a data backup with password hashes, and the export token are committed to Git | `git ls-files` | **Critical** |
| S6 | `GET /api/export-download/{filename}?token=…` serves a zip with `.env` secrets and a full DB dump; the token is in Git | `server.py` (added 2026-12-14), `exports/.token` | **Critical**. Remove the endpoint and the files, then rotate secrets |
| S7 | Stripe webhook skips signature verification when `STRIPE_WEBHOOK_SECRET` is unset, so payments could be faked | `server.py:34535-34545` | High |
| S8 | CORS `*` with credentials; `CORS_ORIGINS` ignored | CORS middleware | High |
| S9 | The global exception handler returns raw exception text | `server.py:502-515` | Medium |
| S10 | AI agents can read and rewrite source code at runtime (`AI_DEVELOPER_MODE` unset) | `ai_senior_developer.py:100-110`, backup files | High |
| S11 | The superadmin account in preview uses a weak, widely shared password (not reproduced here) | Build notes | High. Rotate |
| S12 | No rate limiting or lockout on login, register or forgot-password found | grep for rate limit / lockout found none in auth | Medium |
| S13 | `/docs` and `/openapi.json` are public | FastAPI defaults | Low/Medium |
| S14 | `/api/public/catalogue` with no `tenant` parameter may list items across all tenants | `server.py:5759-5764` | Medium (**verify**) |
| S15 | `BACKUP_ENCRYPTION_KEY` is random per start | `backup_security.py:59` | Medium (data loss) |

**Secrets found in code:**

- The JWT fallback string (S1) is in 3–4 files. Treat it as compromised and replace it with a strong `JWT_SECRET`.
- No live API keys were found in tracked files. The AWS guide only has placeholders.
- **The client must rotate these:** `JWT_SECRET` (set a new one), `EMERGENT_LLM_KEY`, `STRIPE_API_KEY` (if it is a real key), the superadmin and all admin passwords, and any WhatsApp, Google or social tokens stored in the DB. Rotation is needed because the 2026-12-14 export zip and its download link contain the `.env` files.

---

## 9. API AND BACKEND BEHAVIOR

- **Full reference:** `API_REFERENCE.md` lists all 1,037 operations: method, path, handler, declared auth, query params, request-body fields (required marked `*`), response model, and code location. It was generated from the running app's `/openapi.json`. Most handlers return untyped dicts, so the response shapes are "JSON (untyped)". Read the handler for the exact shape.
- **Largest route groups:**
  - `/api/superadmin` (64), `/api/accounting` (31), `/api/orchestrator` (25), `/api/rbac` (19), `/api/auth` (18).
  - `/api/inventory` (17), `/api/customers` (17), `/api/ecommerce` (16), `/api/employees` (16), `/api/training` (16), `/api/ledger` (15), `/api/self-healing` (15).
  - About 15 more groups belong to the AI agents.

### 9.1 Key workflows

- **Purchase invoice (`POST /api/purchase-invoices`):**
  1. Validates supplier, store and lines (`variant_id`, `item_id`, qty, rate, GST).
  2. Adds stock through `InventoryService` (writes `central_stock` and `stock_movements`).
  3. Posts the creditor ledger and the central ledger (`process_purchase_accounting`).

  VERIFIED end to end today for 1 line.
- **Default variant (`POST /api/items/{item_id}/default-variant`, added 2026-12-14):** needs a login. Idempotent: it returns the item's existing variant, or creates one from the item's sku, prices and size and a zero `central_stock` row. VERIFIED with curl (it returned the same id on the second call).
- **Sale and POS (`POST /api/sales` and related):** stock deduction (`process_sale`), the debtor and central ledger, loyalty and vouchers.
- **Returns and exchange:** `process_return` adds stock and `deduct_stock` takes out the replacement item. FROM BUILD NOTES: a fix was made so the parent `item_id` is derived from the variant. Unverified.
- **Stock-transfer delete:** reverses stock depending on status (completed: restore source and remove from destination; pending: restore source). Unverified.
- **Accounting engine:** `server.py:565-1240`. It also posts into the Tally-style `ledgers` and `ledger_transactions`. Party ledger lookup uses `ledger_id`, then the id, then a case-insensitive name regex. **Risk:** a name with regex characters is not escaped.
- **Error handling:** handlers raise `HTTPException` with a `detail` string. Unhandled errors become 500 with the exception text.
- **Retries and rate limits:** none found.

---

## 10. DEPLOYMENT AND OPERATIONS

| Topic | Known | Unknown / how to confirm |
|---|---|---|
| Hosting | Emergent (K8s pod, supervisor; backend on :8001, frontend on :3000, ingress routes `/api`) | Production URL, custom domain, region: check the Emergent dashboard → Deployments |
| Build and deploy | Emergent "Deploy" button builds and publishes. Outside Emergent: `yarn build` plus uvicorn, or the Docker files in `deployment/aws/` | Whether the AWS path was ever used |
| Production config | Needs every Required variable in §7.1 plus `JWT_SECRET`, `STRIPE_WEBHOOK_SECRET`, `AI_DEVELOPER_MODE=monitor_only`, `FRONTEND_URL`, `BACKUP_ENCRYPTION_KEY`; a persistent volume or object storage for uploads | Current production secret set: check Emergent Secrets |
| Logs | Preview: `/var/log/supervisor/backend.*.log` and `frontend.*.log`. The app also writes logs into Mongo (`error_logs`, `system_logs`, `security_logs`) | Production log access: Emergent dashboard |
| Monitoring | In-app agent dashboards; `GET /api/health`. AWS CloudWatch JSON exists but is unused | External uptime monitoring: none known |
| Backups | In-app backup feature (see the key issue in §6.5). Emergent-managed DB backups: **UNKNOWN** | Ask Emergent support |
| Rollback | Emergent has checkpoint rollback in its UI. Git history is squashed (4 commits) | n/a |
| Scheduled jobs | In-process only. No `.emergent/crons.yml` | With 2 uvicorn workers (Dockerfile), the jobs would run twice. Use a single scheduler |
| Support ownership | **UNKNOWN** | Client to name an on-call owner |

---

## 11. TESTING AND QUALITY

- **Backend tests:** `backend/tests/` (90 files). `cd backend && python -m pytest --collect-only -q tests` gave **1,369 tests collected and 3 collection errors** (`test_error_monitoring.py` needs the `REACT_APP_BACKEND_URL` env var; `test_gst_reports.py` hits a `NoneType` attribute error). **I did not run the suite.** Most tests send HTTP requests to the hardcoded preview URL and write data, so they are integration tests that need a running server and seeded credentials.
- **Frontend tests:** none (0 `*.test.*` files). `craco test` would find nothing.
- **Agent test reports:** `test_reports/iteration_1…132.json` are snapshots from AI testing runs. They are not reproducible CI.
- **Untested areas:** returns and exchange stock, transfer-delete reversal, attendance visibility, payments and webhooks, the offline sync and service worker, multi-tenant isolation, RBAC enforcement per route, backup and restore, AI features.
- **Browser and device support:** UNKNOWN. The app is a desktop-first layout (1920 px screenshots). There are PWA manifest and service worker files. Accessibility has not been audited.

### 11.1 Manual test scenarios (priority journeys)

1. **Login and logout** for each role. Check the visible menu against the role (`PermissionContext.js`).
2. **New item with no size or colour:** Purchases → New Purchase → Add Item → pick the item → Create. Expect a success toast and item stock up by the quantity.
3. **POS sale with GST:** print the thermal receipt, download the A4 PDF, and check CGST/SGST and MRP. Expect stock to go down and the customer ledger to post.
4. **Sales return and exchange:** the returned item's stock goes up, the replacement's goes down, and both variant and item totals match.
5. **Stock transfer:** create, receive, then delete. Stock should return to the source and leave the destination.
6. **Employee with no store:** it appears in the Attendance Sheet for a selected store.
7. **Multi-tenant check:** a user of tenant A cannot see tenant B's items, sales or customers (API calls with A's token).
8. **Forgot password:** after the fix, no reset URL in the API response, and an email is received.
9. **Storefront** `/store/<slug>`: browse → cart → Stripe test checkout → webhook marks the order paid (with signature verification).
10. **Unauthenticated file access:** `/api/uploads/applications/...` must return 401/403 after the fix.

---

## 12. KNOWN ISSUES AND TECHNICAL DEBT

| # | Issue | Evidence | Impact | Recommended action | Priority |
|---|---|---|---|---|---|
| K1 | Security items S1–S8 | §8.2 | Account takeover, data leak, legal exposure | Fix before any further release (see §13 Milestone 0) | **P0** |
| K2 | PII and backups in Git; 1.3 GB repository | `git ls-files` | GitHub push leaks data; slow clones | Remove from history (`git filter-repo`), move uploads to object storage | **P0** |
| K3 | Uploads on local disk | Static mount, lint "ephemeral-upload-storage" | Files lost or out of sync across redeploys and replicas | Move to S3-compatible or Emergent object storage with signed, authenticated access | P0/P1 |
| K4 | RBAC module lists drift (94/93/92) across 4–5 sources | Build notes; `RBACPermissionsPage.js`, `RBACAdminPage.js`, `PermissionContext.js`, `/api/permission-modules`, `MODULE_CATEGORIES` | Users see the wrong modules, and the user keeps reporting it | Single backend source; the frontend fetches it | P1 |
| K5 | Monolith of 41.7k lines with duplicate handler names (ruff F811 ×20+), route shadowing (4 cases), undefined `re` (3 uses at `server.py:35308-35419`, which will throw at runtime) | Lint output | Wrong handler may serve a route; crashes | Fix `re` import and shadowed routes now; refactor into routers | P1 |
| K6 | Return, exchange, transfer-delete and attendance fixes unverified | §1.2 | Stock and HR data errors | Run the §11.1 scenarios 4–6 | P1 |
| K7 | Forgot-password email not working | §8 S3 | Users locked out, or insecure links | Integrate an email provider; never return the URL | P0 |
| K8 | "Request object could not be cloned" when adding a product | Build notes; `public/sw.js` edits | Product creation error for some users | Reproduce with DevTools; review `sw.js` fetch handler | P2 |
| K9 | Orphan variants (deleted items) still in the DB | Purchase dropdown showed "Item - xxxx" before the fix | Data clutter; other screens may still show them | Cleanup script; cascade soft-delete | P2 |
| K10 | AI self-healing agents modify code; large telemetry collections | §5.2, §6.4 | Unpredictable code changes, DB bloat, LLM cost | Disable or remove; set `AI_DEVELOPER_MODE=monitor_only` | P1 |
| K11 | `deepface` and `razorpay` imported but not in `requirements.txt` | grep | Face attendance and Razorpay silently disabled on a fresh install | Add them or remove the features | P2 |
| K12 | Hardcoded preview URL in backend and tests | grep (13 occurrences) | Breaks off-Emergent | Move to env | P1 |
| K13 | Node version mismatch (pod 24 vs Dockerfile 18); CRA 5 is deprecated | §4.1 | Build drift | Pin Node via `.nvmrc`; plan migration to Vite | P2 |
| K14 | Background jobs in-process; with multiple workers they duplicate | `background_jobs.py`, Dockerfile `--workers 2` | Double deletions or posts | Single scheduler or a lock | P2 |
| K15 | Test suite not runnable as-is; no frontend tests | §11 | Regressions undetected | Make tests use `BASE_URL` env and seed fixtures; add CI | P1 |
| K16 | 109 blocking lint findings (pre-existing) | Emergent lint gate | Emergent "finish" is blocked; hidden bugs | Fix in batches | P2 |
| K17 | Stray and backup files (root empty files, `*.backup*`, `code_split_backup.*`) | §5.2 | Confusion | Delete | P3 |

---

## 13. REBUILD / CONTINUATION PLAN

### 13.1 Run locally (from repository files; not executed outside Emergent)

1. **Tools:**
   - Python 3.11, Node (use 18 LTS first to match the Dockerfile; Node 24 also works on the pod), Yarn 1.22.22 (`corepack enable && corepack prepare yarn@1.22.22 --activate`).
   - MongoDB 7.0 (the preview pod runs `mongod v7.0.48`, VERIFIED; the production version is UNKNOWN), and MongoDB Database Tools (`mongorestore`).
2. **Code:** clone the GitHub repository after the owner has saved it (§16), or unzip the export.
3. **Backend dependencies:**
   - `cd backend && python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt`.
   - `emergentintegrations==0.1.0` is on Emergent's private package index. On the pod, the index URL is in the env var `EMERGENT_PYPI_INDEX`; outside Emergent, ask Emergent support.
   - If you cannot install it, AI features and the `StripeCheckout` path need re-implementing with the official OpenAI, Gemini or Stripe SDKs, and `EMERGENT_LLM_KEY` will not work.
   - Optionally add `deepface` and `razorpay`.
4. **Frontend dependencies:** `cd frontend && yarn install --frozen-lockfile`.
5. **Environment:**
   - Create `backend/.env` with `MONGO_URL`, `DB_NAME`, `JWT_SECRET` (new strong value), `CORS_ORIGINS`, `FRONTEND_URL`, `BACKUP_ENCRYPTION_KEY`, `AI_DEVELOPER_MODE=monitor_only`, plus the optional keys in §7.1.
   - Create `frontend/.env` with `REACT_APP_BACKEND_URL=http://localhost:8001` (the frontend calls `${REACT_APP_BACKEND_URL}/api/...`).
6. **Database:**
   - `mongorestore --uri="<MONGO_URL>" <dump-folder>`. The dump folder is `database_dump/` in the export zip; restore into the same `DB_NAME`, or use `--nsFrom/--nsTo` to rename.
   - Indexes are recreated by the backend on startup.
   - For a clean start, an empty DB works too: the first `POST /api/auth/register` becomes admin of a new tenant.
7. **Uploads:** extract the images zip into `backend/uploads/` (the zip contains `images/`). Do not put personal documents into Git.
8. **Run:**
   - `uvicorn server:app --host 0.0.0.0 --port 8001 --reload` (from `backend/`).
   - `yarn start` (from `frontend/`). Open `http://localhost:3000`.
9. **Verify:**
   - `curl localhost:8001/api/health` returns `healthy`.
   - Log in, then run the §11.1 scenarios 1–3.

### 13.2 Build and deploy (outside Emergent)

- **Build:** `yarn build` in `frontend/`, then serve `frontend/build` with nginx (see `deployment/aws/nginx.conf`). Run the backend with uvicorn behind the same domain, with `/api` proxied to :8001.
- **Infrastructure:** managed MongoDB (for example Atlas), object storage for uploads, a secrets manager, HTTPS with a domain, and the Stripe webhook pointed at `/api/webhook/stripe`.
- **Reference IaC:** the AWS ECS/Fargate files in `deployment/aws/` are a starting point only. They are unverified, and `docker-compose.prod.yml` references only `AWS_REGION`.

### 13.3 Milestones

| # | Milestone | Depends on |
|---|---|---|
| M0 | **Security and privacy containment:** fix S1–S8, purge PII from the repo and history, rotate secrets, remove the export endpoint and `exports/`, authenticate file access | none |
| M1 | **Portability:** remove hardcoded URLs; make CORS and env config-driven; decide on `emergentintegrations` vs direct SDKs; pin runtime versions; reproducible local setup | M0 |
| M2 | **Storage:** move uploads to object storage with authorised, signed URLs; migrate existing files | M0 |
| M3 | **Quality baseline:** fix the lint P1s (`re`, shadowed routes, duplicate handlers); make pytest config-driven; CI; smoke tests for the §11.1 journeys | M1 |
| M4 | **Business-flow verification and fixes:** returns and exchange, transfer delete, attendance, purchase, RBAC single source of truth | M3 |
| M5 | **Email and payments:** reset-password email, Stripe live mode with webhook secret, Razorpay decision | M0, M1 |
| M6 | **Refactor:** split `server.py` into routers and services by domain; remove or disable the AI auto-fix agents and their telemetry collections | M3 |
| M7 | Backlog features (HSN GST mapping, WhatsApp/AiSensy, store subdomains) | M4–M6 |

### 13.4 Questions to answer before implementation

See §15.

---

## 14. HANDOFF INVENTORY AND GAPS

| Item | Available here? | Evidence/location | Who must provide it | How to obtain it | Status |
|---|---|---|---|---|---|
| Full source code | Yes | `/app` on the Emergent pod; `exports/erp_full_export.zip` | Owner | Emergent "Save to GitHub", or the zip link | Available. **Not yet in GitHub** |
| Git history | Partial (4 squashed commits) | `/app/.git` | Owner / Emergent | Save to GitHub pushes the current history | Limited history |
| Repository URL, branch, latest commit | **No** | No remote; README mentions `github.com/Mmahinbhat/client-project` (unverified) | Owner | Create a private client-owned repo, use Save to GitHub, then report the URL, branch and commit | **Missing** |
| Production database export | **No** | n/a | Owner | Emergent Deployment → Database (Mongo viewer JSON per collection) or Emergent support | **Missing** |
| Preview/test database export | Yes | `database_dump/` inside `exports/erp_full_export.zip` (2026-12-14) | n/a | Download link (private; see the checklist) | Available. **Contains personal data** |
| Uploaded files (preview) | Yes | `exports/erp_uploads_images.zip` (1.3 GB, product images); applicant and employee documents are in the main zip and in Git | n/a | Download link | Available. **Contains personal data** |
| Uploaded files (production) | **No** | Production pod local disk | Owner / Emergent | Emergent support | **Missing, and they may already have been lost on redeploys** |
| Env-variable names | Yes | §7.1 | n/a | This document | Complete |
| Env-variable values | Preview: yes (`.env` in the zip). Production: no | Emergent Secrets panel | Owner | Copy from Emergent Secrets; send through a password manager; **rotate** | Production values missing |
| Hosting, domain and DNS access | **No** | `bijnisbooks.com` referenced in code | Owner | Registrar and DNS provider credentials | **Missing** |
| Emergent account access | **No** | n/a | Owner | Invite the new team or transfer | **Missing** |
| Third-party accounts and billing (Stripe, Razorpay, SendGrid/Resend, Google Cloud, AiSensy, Facebook, Daily.co, GSTIN APIs) | **No** | §7.2 | Owner | Admin invites to each service | **Missing** |
| App store accounts | Not applicable | Web app and PWA only; no native app found | n/a | n/a | N/A |
| Brand files | Partial | `frontend/public/icons`, `design_guidelines.json` | Owner | Original logo and brand guide | Partial |
| Product specs | Partial | `memory/PRD.md`, `memory/CHANGELOG.md`, this document | Owner | Confirm the roadmap | Partial |
| Designs (Figma etc.) | **No** | n/a | Owner | Design files, if any | Missing / unknown |
| Legal: privacy policy, terms, DPDP/consent for Aadhaar and biometrics | **No** | Not found in code | Owner / legal | Provide documents | **Missing** |
| Support contacts and on-call owner | **No** | n/a | Owner | Name them | Missing |
| Test accounts | Partial | Superadmin exists in preview; `memory/test_credentials.md` is **missing** | Owner | Create fresh test users after rotation | Partial |

---

## 15. OPEN QUESTIONS FOR THE CLIENT

1. **Ownership:** who is the legal owner of the code, data and Emergent account? Which GitHub organisation or account should own the new **private** repository, and which branch name?
2. **Production:** what is the production URL or custom domain? Is it still live, and who can access Emergent Deployments and Secrets?
3. **Data:** is the preview data real customer or employee data? Must production data be migrated? Is there a retention policy for Aadhaar and PAN images, face data and body measurements, and a consent record?
4. **Sign-up:** should public self-registration exist at all? If so, which role and tenant should a new sign-up get?
5. **Email:** which provider and sender domain should send reset and other email?
6. **Payments:** are Stripe and/or Razorpay used in production today? Who owns those accounts? Which is primary?
7. **AI:** keep the AI features? If moving off Emergent, will you supply your own OpenAI, Gemini or Anthropic keys? Can the self-healing and auto-fix agents be removed?
8. **Hosting:** stay on Emergent or move (AWS per the existing guide, or another provider)?
9. **RBAC:** what is the definitive module list and per-role defaults (currently 92–94 modules)?
10. **Accountant persona:** does it need its own role?
11. **Ranking:** which unverified fixes (returns/exchange, transfer delete, attendance, the "Request could not be cloned" error) are most urgent for daily operations?
12. **Devices:** what are the browser and device targets (POS tablets? thermal printer models)?

---

## A. One-page quick start

**What it is.** BijnisBooks is a multi-tenant retail ERP: POS, inventory, purchases, GST, accounting, HR and a storefront. The stack is React 19 (CRA + CRACO, Tailwind and shadcn) with FastAPI on Python 3.11 and MongoDB (Motor). The backend is almost entirely `backend/server.py` (41.7k lines, about 1,000 REST routes under `/api`).

**Before anything else (P0):**

1. **Do not push to GitHub** until these are removed from the repository and its history: `backend/uploads/`, `uploads/`, `backup_full_*.json` and `exports/.token`.
2. Set a strong `JWT_SECRET`.
3. Lock down `/api/auth/register` and `/api/auth/forgot-password`, and remove `/api/export-download`.
4. Put `/api/uploads` behind authentication.
5. Rotate all secrets and admin passwords.

**Run it:**

```bash
# backend
cd backend && python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
# backend/.env: MONGO_URL, DB_NAME, JWT_SECRET, CORS_ORIGINS, FRONTEND_URL, BACKUP_ENCRYPTION_KEY, AI_DEVELOPER_MODE=monitor_only, EMERGENT_LLM_KEY, STRIPE_API_KEY, STRIPE_WEBHOOK_SECRET
mongorestore --uri="$MONGO_URL" ./database_dump      # optional
uvicorn server:app --host 0.0.0.0 --port 8001 --reload
# frontend
cd frontend && yarn install && echo "REACT_APP_BACKEND_URL=http://localhost:8001" > .env && yarn start
```

**Check it:** `GET /api/health` returns `healthy`. Then log in, create a purchase invoice, make a POS sale and print it.

**Key files:**

- `backend/server.py`: everything. RBAC at line 1274, auth at 2491–2613.
- `backend/inventory_service.py`: stock.
- `frontend/src/App.js`: shell and navigation.
- `frontend/src/contexts/PermissionContext.js`: menu permissions.
- `frontend/src/utils/invoicePdfGenerator.js`: A4 invoice.

**Reference:** `API_REFERENCE.md`, `DATABASE_COLLECTIONS.md`, `EXPORT_CHECKLIST.md`.

**Off-Emergent caveat:** `emergentintegrations` and `EMERGENT_LLM_KEY` only work with Emergent. Replace them with direct SDKs and your own keys.

## B. Prioritized checklist for the owner

See `EXPORT_CHECKLIST.md`. In short:

1. Revoke the export download link and rotate every secret and password.
2. Create a private client-owned GitHub repo, and push only after the PII purge.
3. Export the production DB.
4. Export production uploads.
5. Copy the production secrets securely.
6. Grant access to the domain, DNS, Stripe and other services.
7. Provide legal and consent documents.
8. Answer §15.

## C. Not inspected or not verified

- **Production:** the URL, database, uploads, secrets, logs, backups, traffic and uptime. No access.
- **GitHub:** any GitHub repository (no remote configured; I cannot push or read private repos).
- **Behaviour:** end-to-end payments, webhooks, email, WhatsApp, Google OAuth, Daily.co, GSTIN APIs and all AI features.
- **Tests:** the backend test suite was only collected, never executed. There are no frontend tests.
- **Builds:** the Docker and AWS deployment files were never built or run.
- **Recent fixes:** returns and exchange, transfer delete and attendance were not verified in the UI.
- **Runtime behaviour:** of the AI agents.
- **Page-level details:** form validation and loading or error states per page. Only the screens I opened were seen (Login, Dashboard, Purchase Invoices).
- **Data:** whether the preview data is real; the production MongoDB version.
- **Exploits:** none of the security findings were exploited or tested destructively. They come from reading the code, except S4, which was confirmed with one HTTP status check.

## 16. Moving the source code to a new GitHub repository

**Status: NOT DONE. Blocked.**

1. **Why it is blocked:** this agent cannot push to GitHub. Emergent's "Save to GitHub" button must be used by the account owner (it needs a paid Emergent plan and a GitHub connection).
2. **Do not push yet:** the repository currently tracks personal-data files and the export token (§8 S4–S6).

**Steps for the owner:**

1. In GitHub, create a **new private repository** owned by the client (for example `client-org/bijnisbooks-erp`). Do not add a README.
2. First, ask the developer or agent to:
   - remove from Git tracking and add to `.gitignore`: `backend/uploads/`, `uploads/`, `backup_full_*.json`, `exports/`, `backend/*backup*`, `backend/*_backups/`, `frontend/src/**/*backup*`, `*.bak`;
   - remove the `/api/export-download` endpoint.

   Because Emergent pushes its existing history, these files are also in the old commits. After pushing, a developer should rewrite history with `git filter-repo --path backend/uploads --path uploads --path-glob 'backup_full_*.json' --path exports --invert-paths` and force-push. Alternatively, push a fresh squashed history.
3. In Emergent:
   1. Wait until the agent is idle.
   2. Click **Save** (or **+**) in the chat bar, then **Save to GitHub**.
   3. Choose the account, then the new repo, then the branch (`main`).
   4. Confirm.
4. **Verify on GitHub:**
   - The latest commit hash matches `git log -1 --format=%H` in Emergent.
   - No `.env`, `uploads/`, `backup_full_*.json` or `exports/` paths are present.
   - Search the repo for `JWT_SECRET`, `sk_live`, `mongodb+srv` and `EMERGENT_LLM_KEY=`.
5. **Report back:** the repository URL, branch and commit hash.
6. **What a code push never transfers:** the production database, uploaded files and secret values. Export those separately (see `EXPORT_CHECKLIST.md`).
