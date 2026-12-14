# BijnisBooks ERP: Export and Handover Checklist (for the owner)

Prepared 2026-12-14. These are things that **cannot** be obtained from inspecting the code, or that this agent has no access to. Work through them in order. Send every secret through a password manager or a secrets vault, **never by chat or email**.

## P0: do first (security containment)

- [ ] **Revoke the 2026-12-14 export download links.** They contain the `.env` files and a full database dump.
  - Ask the developer to delete `/app/exports/` and to remove the `GET /api/export-download/{filename}` endpoint from `backend/server.py`.
  - The current token is committed in Git (`exports/.token`).
- [ ] **Rotate secrets.** Generate and set a new strong `JWT_SECRET` (it is not set today). Rotate `EMERGENT_LLM_KEY` (Emergent → Profile → Universal Key) and `STRIPE_API_KEY` if it is a real key. Change the superadmin and all admin passwords. Rotate any WhatsApp, Google or social tokens saved in the app's settings.
- [ ] **Do not push to GitHub until the PII purge is done.** Personal-data files, a data backup and the export token are tracked in Git (HANDOFF.md §16).
- [ ] **Decide the immediate fixes** for open sign-up, the forgot-password link leak and public `/api/uploads` (HANDOFF.md §8, S2–S4).

## P1: code and repository

- [ ] **Create a private GitHub repository** owned by the client organisation. Record: owner/org, repository name, default branch.
- [ ] **Push with Emergent "Save to GitHub"** after the purge (account owner only; needs a paid plan).
- [ ] **Record the results:** repository URL, branch, commit hash (it must match `git log -1` in Emergent). Confirm that no `.env`, `uploads/`, `backup_full_*.json` or `exports/` paths are in the repo.
- [ ] **Confirm whether `github.com/Mmahinbhat/client-project`** (mentioned in `README.md`) is related, and who controls it.
- [ ] **Get access to `emergentintegrations`** (Emergent private package index; ask Emergent support), or approve replacing it with direct OpenAI, Gemini or Stripe SDKs.

## P1: data

- [ ] **Production database export:** Emergent → Deployment → Database / Mongo viewer. Download every collection as JSON, or ask Emergent support for a `mongodump`. Record the date and time of the export.
- [ ] **Production uploaded files:** product images, employee and applicant documents, invoice PDFs. They are on the production pod's local disk. Ask Emergent support whether they still exist and how to export them.
- [ ] **Preview DB and uploads** (already exported 2026-12-14). Download, verify, store encrypted, then let the links be revoked.
- [ ] **Confirm whether preview data is real** personal data, and whether it may be used for testing.
- [ ] **Data protection documents:** privacy policy, consent records for Aadhaar and PAN uploads, face biometrics and body measurements, and a retention policy.

## P1: secrets and configuration (values via a vault only)

Production values come from Emergent → Deployment → Secrets / Environment.

- [ ] `MONGO_URL`, `DB_NAME` (production)
- [ ] `JWT_SECRET` (new)
- [ ] `CORS_ORIGINS` (list of real domains)
- [ ] `FRONTEND_URL` (public app URL used in reset links)
- [ ] `BACKUP_ENCRYPTION_KEY` (new; keep it permanently, or backups cannot be decrypted)
- [ ] `EMERGENT_LLM_KEY`, or the replacement provider keys
- [ ] `STRIPE_API_KEY` (live and test), `STRIPE_WEBHOOK_SECRET`
- [ ] `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `REACT_APP_RAZORPAY_KEY_ID` (if used)
- [ ] `SENDGRID_API_KEY` or `RESEND_API_KEY`, plus a verified sender domain
- [ ] `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, plus the OAuth redirect URIs registered in Google Cloud
- [ ] `DAILY_API_KEY` (if Training Center video is used)
- [ ] `AI_DEVELOPER_MODE=monitor_only` (or remove the agents)
- [ ] `REACT_APP_BACKEND_URL` (production frontend build)

## P2: accounts, access and billing ownership

- [ ] **Emergent account:** owner, plan, billing; invite the new team, or transfer.
- [ ] **Domain** `bijnisbooks.com` (and any custom domain): registrar login, DNS provider, SSL.
- [ ] **Stripe:** account owner, live mode status, webhook endpoints currently registered.
- [ ] **Razorpay**, **SendGrid/Resend**, **Google Cloud** (Business Profile API), **AiSensy** (WhatsApp), **Facebook / Meta** app, **Daily.co**, **GSTIN lookup** API providers: admin invites, and who pays.
- [ ] **App store accounts:** not applicable (web and PWA only). Confirm that there are no native apps.

## P2: product and business

- [ ] Brand assets (logo source files, colours, fonts) and any design files (Figma etc.)
- [ ] Definitive RBAC module list and default permissions per role
- [ ] Priority list of open bugs (returns/exchange, transfer delete, attendance, product-add error)
- [ ] Support contacts, on-call owner, and an SLA for production issues
- [ ] Answers to HANDOFF.md §15 (Open questions)

## Not transferable by a code push (reminder)

A GitHub push does **not** include the production database, uploaded files, secret values, the Emergent deployment configuration, or third-party account access. Each must be handed over separately, as listed above.
