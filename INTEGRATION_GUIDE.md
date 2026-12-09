# ISPPD 3 Grant Forms — Integration Package (React + FastAPI + MSSQL)

This folder contains **only the 3 ISPPD Grant Forms** (no standalone test server, no SQLite files, no sample member dumps) ready for your development team to plug behind **one button** in the main ISPPD website.

## Included Forms & Logic
1. **ISPPD Travel Grant Application – 2026-27** (`TRAVEL_LIFE` — Life Members only, 02 grants × Rs. 50,000)
2. **ISPPD Research Assistance Grant – 2026-27 (Life Members)** (`RESEARCH_LIFE` — Life Members only, 10 grants × Rs. 25,000)
3. **ISPPD Research Assistance Grant – 2026-27 (Student Members)** (`RESEARCH_STUDENT` — Student Members only, 25 grants × Rs. 10,000, 1st & 2nd year PG only)

Features built in:
- Auto-filters grant dropdown by logged-in member's membership (`LIFE` vs `STUDENT`)
- Enforces 3-year cooling-off, 5-year Life membership + 3 national events (Travel), and PG Year 1–2 (Student)
- Exact verbatim Terms & Conditions, release clauses, and Declarations from the 3 official PDFs
- Word/character counters, interactive Gantt chart builder, CTRI conditional check for RCTs, and 2-Folder PDF + ZIP export (`Folder 1` full signed + enclosures, `Folder 2` blinded Part III only)

---

## Step 1 — MSSQL Database (Run Once)
Execute `sql/mssql_schema.sql` against your live ISPPD MSSQL database. It creates:
- `dbo.grant_applications`
- `dbo.grant_attachments`

---

## Step 2 — FastAPI Backend Integration
1. Install `reportlab` in your backend environment (`pip install reportlab`).
2. Copy `backend/grants/` into your existing FastAPI `app/` directory.
3. Edit `grants/dependencies.py`:
   - Point `get_db` to your existing SQLAlchemy MSSQL `get_db`.
   - Point `get_current_member` to your existing JWT/session auth dependency and return `MemberOut` populated from your live MSSQL Members table.
4. Edit `grants/models.py` line 6 to use your app's shared `Base` (`from app.database import Base`).
5. Mount the router in your main FastAPI `main.py`:
   ```python
   from app.grants import grants_router
   app.include_router(grants_router, prefix="/api/grants")
   ```

---

## Step 3 — React Frontend Integration (One Button in Main Portal)
1. Copy `frontend/grants/` into your existing React `src/` directory.
   - All CSS in `grants.css` is scoped under `.isppd-grants-scope`, so it will not affect your main site's styles.
2. If your live API requires a Bearer token header (`Authorization: Bearer ...`), add it in `grants/grantsApi.js` (or pass `credentials: "include"` if cookie-based).
3. Add **one button** on your logged-in member dashboard (or mount at route `/grants`):
   ```jsx
   import { useState } from "react";
   import GrantPortal from "./grants/GrantPortal";

   export function GrantsLauncher({ loggedInMember }) {
     const [open, setOpen] = useState(false);

     return (
       <>
         <button onClick={() => setOpen(true)}>
           Apply for ISPPD Grants
         </button>

         {open && (
           <GrantPortal
             memberRegNo={loggedInMember.isppdRegNo}
             onClose={() => setOpen(false)}
           />
         )}
       </>
     );
   }
   ```
   When `memberRegNo` is passed, `GrantPortal` skips the login screen completely, fetches the logged-in member's profile automatically from `/api/grants/me`, and renders only their eligible form(s).
