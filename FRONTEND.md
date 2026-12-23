# Prayer Tracker frontend guide

**Status** — Draft for discussion. The project uses React with a minimal setup. This guide proposes defaults for the remaining choices. The setup commands apply when frontend work begins.

## Code of conduct

- Treat contributors with respect. Harassment, discrimination, intimidation and personal attacks are unacceptable.
- Review the change itself. Describe the behavior you observed, why it matters and how to reproduce it. Distinguish blocking issues from suggestions.
- Ask for context before assuming intent. If a disagreement stalls a review, summarize the options and ask the project maintainer to decide.
- Protect users’ privacy. Use fictional prayer histories and accounts in examples, fixtures, screenshots and bug reports. Remove cookies, keys and personal details from logs.
- Report conduct concerns privately to the project maintainer. Share only the details needed to investigate. The maintainer should handle reports discreetly and prevent retaliation.

## Proposed setup

Keep one React application in `frontend/`, alongside Django’s `manage.py`. Start with Vite, strict TypeScript, React Router, CSS Modules and native `fetch`. Use npm and commit the frontend lockfile with intentional dependency changes.

### First setup

Run once from the repository root when creating the frontend.

```sh
npm create vite@latest frontend -- --template react-ts
cd frontend
npm install
npm install react-router-dom
npm install --save-dev prettier
```

Keep the React template’s ESLint configuration and enable strict TypeScript checks. Add a `format:check` script that runs `prettier --check src`. Keep the build script’s TypeScript check.

In `frontend/vite.config.ts`, add the development proxy inside the existing Vite configuration. Keep the React plugin.

```ts
server: {
  proxy: {
    "/api": "http://127.0.0.1:8000",
  },
},
```

### Daily development

Start Django on port 8000 using the configured backend environment. In a second terminal, run the following from the repository root.

```sh
cd frontend
npm ci
npm run dev
```

Run `npm ci` on a fresh checkout or after the lockfile changes. Open the URL Vite prints. The browser should send requests to relative `/api/` paths through the proxy.

**Backend dependency** — The target API in [PER-25](https://kan.bn/cards/jyobuxite5pm) uses `/api/`. The initial Django implementation mounts prayer routes under `/tracker/`. Confirm the relevant endpoint exists before connecting a page. Keep any temporary development fixtures separate from production code.

## Where code belongs

Create directories as features need them.

| Path under frontend/src | Responsibility |
| --- | --- |
| `main.tsx`, `App.tsx`, `routes.tsx` | Application startup, shared providers and route definitions |
| `api/client.ts` | Request handling, session credentials, CSRF and error parsing |
| `api/auth.ts`, `api/prayers.ts` | Typed functions for each API area |
| `features/` | Pages, components, hooks and types specific to auth, prayers, statistics, catch-up or settings |
| `components/`, `layouts/` | Controls and page layouts used across features |
| `styles/` | Global styles and shared design tokens |
| `hooks/`, `types/`, `utils/` | Shared hooks, types and pure helpers used by multiple features |

Keep a component’s styles beside it. For example, keep `PrayerTable.tsx` and `PrayerTable.module.css` in `features/prayers/` until another feature needs the table.

## Coding conventions

### React and TypeScript

- Use function components and named exports. Keep one primary component per file.
- Use local state for forms, filters and page data. Use context for the signed-in user. Derive values during rendering when possible.
- Use effects to synchronize with external systems. Cancel obsolete requests or ignore stale responses when the user changes dates or leaves a page.
- Keep presentation components independent of network requests. Pass data and callbacks through typed props.
- Type component props, request bodies and responses. Prefer interfaces for object shapes and type aliases for unions. Narrow `unknown` values before use. Avoid `any` and non-null assertions.
- Prefer early returns and focused functions. Split components when their responsibilities diverge. Treat line counts as a review prompt.
- Start with native forms and browser APIs. Explain the need and maintenance cost of any new dependency in the PR.

| Item | Example |
| --- | --- |
| Component and stylesheet | `PrayerTable.tsx`, `PrayerTable.module.css` |
| Hook and helper | `usePrayers.ts`, `formatTime.ts` |
| Type and props | `Prayer`, `PrayerTableProps` |
| Local value and boolean | `prayerCount`, `isLoading` |
| Handler and callback prop | `handleSubmit`, `onSubmit` |
| Shared constant | `MAX_NOTE_LENGTH` |

### API and prayer data

- Centralize requests in `api/client.ts`. Use same-origin credentials and Django sessions. Keep credentials out of browser storage.
- Fetch `/api/auth/csrf/` before the first write. Read the current `csrftoken` cookie for each unsafe request and send it as `X-CSRFToken`, including for login and registration.
- Handle empty responses, JSON validation errors and network failures. Redirect to login only when the session is missing. A CSRF rejection also returns 403 and needs a different message.
- Preserve API field names at the network boundary. Django owns prayer windows, statuses, statistics and amounts owed. Display the server’s updated values after each successful write.
- Format timestamps in the user’s configured IANA time zone. Keep calendar dates such as `2026-12-17` as dates. Converting them through UTC midnight can shift the displayed day.
- Show loading, empty, error and success states. Disable pending submissions, especially “Made up one”. Never automatically retry a make-up request after an uncertain result. Refresh the balance first.

### Styling and accessibility

- Use CSS Modules for local styles and CSS variables for color, typography, spacing and radii. Prefer mobile-first layouts.
- Use semantic buttons, labeled inputs, table headers and visible keyboard focus. Pair status colors with readable text.
- Preserve user input on errors. Associate validation messages with fields and announce important asynchronous updates.
- Keep copy easy to translate. Verify narrow screens, long labels and keyboard navigation. Add theme and localization dependencies only once the scope is agreed.

## Contribution workflow

1. Use one ticket per branch, for example `PT-016-frontend-setup`. Include the ticket ID in commits and the PR title.
2. Keep changes scoped to the ticket. Preserve unrelated local edits. Keep `uv.lock` and `pyproject.toml` changes local unless explicitly requested.
3. Exclude secrets, local databases, `node_modules/`, `dist/` and generated caches from commits. Check the staged diff before pushing.
4. Run the checks below from `frontend/` once the setup scripts exist. Document anything that could not be verified.
5. Open a PR against `main`. Include the behavior change, verification steps, API dependencies and sanitized screenshots for visible changes.

```sh
npm run lint
npm run format:check
npm run build
```

For example, a prayer-page change should be checked by switching dates quickly, recording a prayer, refreshing the page and confirming that the saved time and status still match. Repeat with a failed request and confirm the page offers a safe recovery.

## Decisions still open

- Confirm npm, CSS Modules and native forms as the starting defaults.
- Decide whether v1 includes dark mode and Uzbek translations.
- Decide when to introduce Vitest and Testing Library. The current overview defers frontend tests until after v1.
- Revisit a server-state library if multiple pages need shared caching and invalidation.
