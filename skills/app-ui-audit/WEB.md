# Web apps and sites

Use this instead of the mobile tools in steps 2 and 3. The rules, ranking, report and fix steps do not change.

## Run and move through it

Start the dev server or use the URL the user gave. Use the browser tools you already have. If there are none, use Playwright:

```
npx -y playwright install chromium
npx -y playwright screenshot --viewport-size=390,844 --color-scheme=light http://localhost:3000 shots/home-phone.png
```

For anything behind a click, a form or a sign-in, write a short Playwright script, save it in `ui-audit/flows/`, and replay it after the fixes. Sign in with a test account the user gives you. On a live site, only look: never submit forms, buy anything, or change data.

List every page from the router, plus dialogs, menus, the 404 page, and signed-out and signed-in versions.

## Capture

Every page at phone and desktop size first. Then the other variants for the home page, the main task, pricing and forms.

| Variant | How |
| --- | --- |
| Phone | 390×844, then 320 wide to find overflow |
| Tablet | 768×1024 |
| Desktop | 1440×900 |
| Dark mode | `--color-scheme=dark`, if the site supports it |
| Zoom 200% | a 720×450 window with device scale factor 2, which is what a 1440×900 window shows at 200% |
| Reduced motion | `reducedMotion: "reduce"` in the Playwright context |

Use window-sized screenshots in the report. A full-page capture is fine for your own look, but it is too long to read as evidence.

Record motion with Playwright's `recordVideo` option, then make a frame sheet with the ffmpeg command in SKILL.md.

## Check as well

- **Floor:** no sideways scrolling at 320 wide.
- **Floor:** everything works by keyboard, in a sensible order, with a visible focus ring.
- **Floor:** contrast, labels on inputs, and alt text on images that carry meaning.
- Lines of reading text are about 45 to 75 characters.
- Hover adds something, but nothing depends on it. On a touch screen, no hover style stays stuck after a tap.
- Text inputs are at least 16px, or iPhones zoom the page.
- Full-height layouts use `100dvh`, and content clears the notch with `env(safe-area-inset-*)`.
- Nothing jumps while the page loads: images have sizes, fonts swap without moving the text.
- The page still looks intentional between breakpoints. Drag the width slowly from 390 to 1440.
- Links look like links, and the current page is marked in the navigation.
- Page title, favicon and share image are set.

If these skills from github.com/emilkowalski/skills are installed, use `mobile-native` for phone fixes, `break-ui` for worst-case data and `fix-layout-shift` for jumps. They are written for the web, so do not use them on native apps.
