# GameVerse

A React + Vite browser gaming platform built around the existing **Shadow Escape** project. Six real games, a searchable library, categories, favorites and recent games, individual game details and an isolated game player. No backend or account is needed.

## What was preserved

The original `shadow-escape/` folder and `Shadow-Escape.zip` are retained. The original engine and CSS are copied **without changes** into `public/games/shadow-escape/`. Its HTML entry is named `play.html`; the only addition is a small `bridge.js` adapter for portal pause, restart, sound and ready messages. The twelve-room world, randomized progression, puzzles, guard AI, inventory, raycast renderer and escape loop are preserved.

The shared conversation reference could be opened, but its message content was not exposed. The existing source, previous game brief and current platform brief supplied the implementation context.

## Playable collection

| Game | Experience | Controls |
| --- | --- | --- |
| Shadow Escape | First-person stealth heist, three fragments and extraction | Desktop keyboard / mouse |
| Neon Drift | Endless traffic avoidance with increasing speed | Keyboard / touch buttons |
| Snake Protocol | Classic snake with increasing pace | Keyboard / swipe / touch buttons |
| Mind Match | Randomized eight-pair memory game | Mouse / touch / keyboard focus |
| Slide Society | Solvable fifteen-tile sliding puzzle | Mouse / touch / arrows |
| Three in a Row | Tic-tac-toe against minimax AI or a local friend | Mouse / touch / keyboard focus |

No fake ratings, player counts, login links or coming-soon Play buttons are included.

## Local development

Requires **Node.js 22.12 or later**. From this project root:

```sh
npm install
npm run dev
```

Open the address Vite prints. This is a React application: serve it with Vite or a static server after building. Do not open the root HTML via `file://`.

The repository includes a `pnpm-lock.yaml`, so for the exact verified dependency tree use:

```sh
corepack enable
pnpm install --frozen-lockfile
pnpm dev
```

The original standalone Shadow Escape still works by directly opening `shadow-escape/index.html`.

## Production build and checks

```sh
npm run build
npm test
npm run preview
```

`dist/` is the complete static deployable site. `npm test` runs Node’s built-in regression tests and the existing Shadow Escape simulation checks. Build before tests because deployment assets are checked too. The build lazily splits page bundles. Iframes do not load until their game is launched; only lightweight local SVG artworks load while browsing.

## Architecture

```text
src/
  components/       Shared nav, footer, cards, filters, SEO, details and player
  context/          Browser-local favorites and recent games
  data/games.js     Single source of game metadata and launch paths
  pages/            Home, catalog, categories, details, library, about and 404
  styles/           Responsive portal design
  utils/            Catalog filtering and safe local persistence
public/
  art/              Six original procedural SVG game artworks
  games/
    shadow-escape/  Preserved engine plus portal bridge
    common/         Shared mini-game shell, pure logic and styles
    snake/          Game entry and engine
    racing/
    memory/
    puzzle/
    tic-tac-toe/
scripts/            Optional artwork regeneration
tests/              Platform and gameplay regression tests
shadow-escape/      Original game and its original verification suite
```

React Router handles `/`, `/games`, `/games/:id`, `/categories`, `/popular`, `/new`, `/library`, `/about` and unknown routes. Every game remains a separate document with its own controls and game loop. The wrapper exchanges only allowlisted `gameverse` messages, validated against both the same origin and the expected frame window. Games can be played independently at `/games/<id>/play.html`.

`play.html` is intentional: an `index.html` in a public game folder could shadow the React details route on static hosts. Platform routes and raw game assets therefore remain distinct.

## Add another game

1. Place its browser files in `public/games/<your-id>/`, using **`play.html`** as the entry. Use relative paths within the game.
2. Add local artwork in `public/art/`.
3. Add one entry to `src/data/games.js` with a unique `id`, title, description, thumbnail, category, tags, order, added date, controls, how-to instructions and `path: '/games/<your-id>/play.html'`.
4. Set `featured` and `popular` as desired. The catalog, search, related games, category counts, favorites and detail route update from this metadata. Only one game should be featured.
5. Implement the small player bridge. Send `{channel:'gameverse',action:'ready'}` to the same-origin parent when ready. Accept `pause`, `resume`, `restart`, and `sound` with an `enabled` boolean. Report `{channel:'gameverse',action:'state',paused:true|false}`. Validate `event.origin` and `event.source`; see Shadow Escape’s adapter. Register its metadata in `common/boot.js` only if reusing the mini-game shell.
6. Build, test and verify its controls and assets.

To extend the category list, add an entry to the exported `categories` in the same metadata file. New games can introduce additional engines without changing the portal.

## Deploy to Netlify

1. Push this project root to a GitHub repository. Do not commit `node_modules/` or `dist/`.
2. In Netlify, choose **Add new project → Import an existing project** and select the repository.
3. Build command: **`npm run build`**. Publish directory: **`dist`**. Leave the base directory at the repository root.
4. The included `netlify.toml` configures Node 22, security headers and SPA fallbacks. Netlify detects the pnpm lockfile for dependency installation.
5. Deploy, then verify `/games/shadow-escape` and `/games/shadow-escape/play.html`, including a direct refresh. Existing static files take precedence over the non-forced SPA fallback, so JavaScript, art and game documents are served normally.

For manual deployment, run the production build and upload the contents of `dist/` (or drag the folder into Netlify Drop). `_redirects` is included in the build.

## Deploy to Vercel

Import the GitHub repository, select the **Vite** preset, use `npm run build`, and output `dist`. The included `vercel.json` handles SPA route refreshes while leaving `/games/<id>/play.html` and related assets intact.

There are no localhost URLs in the production bundle and no required environment variables or credentials. Update Open Graph metadata with your final absolute site URL and sharing image after choosing a domain. Client titles and descriptions update per route; social crawlers that do not run JavaScript see the generic homepage metadata.

## Behavior, privacy and limitations

- Favorites, recent games and mini-game personal bests use safe local storage wrappers. Storage denial never blocks playing; those values simply will not persist.
- Current rounds and Shadow Escape progress are not saved. Restart and leaving a game discard the current round. Progress is not shared across devices.
- Shadow Escape is first-person **2.5D raycasting**, with billboard props, and requires a desktop keyboard. The existing game has no polygon-mesh or multi-floor engine; no decorative staircases were added to imply working upper floors.
- The other five games support touch. Fullscreen, pointer lock and Web Audio are feature-dependent and have fallbacks. Fullscreen failure uses an expanded player; Shadow Escape supports arrow-key camera controls.
- Google fonts are optional, with system-font fallbacks. All artwork and gameplay assets are local.
- Accounts, remote leaderboards, multiplayer, comments, ratings, admin tools, cloud saves and analytics remain future work. No credentials or nonfunctional UI for them are shipped.
- Hosting configuration is included; connecting a repository and making an actual public deployment requires your Netlify/Vercel account. No public deployment was performed.

## Files added and changed

Created the React source, six local artworks, isolated public game entries, five new game engines, shared mini-game utilities, Shadow Escape adapter, package/lock/build files, host configuration, tests and this README. The original `shadow-escape/` source remains unchanged.
