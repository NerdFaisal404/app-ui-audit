# App UI Audit

A skill for coding agents. It runs your finished app, looks at every screen, and tells you exactly what makes it look unprofessional. You choose what gets fixed.

Works with Flutter, SwiftUI, Jetpack Compose, React Native, and web apps.

![Example report for a made-up plant app: a verdict, a table of areas, and findings with marked screenshots](docs/example-report.png)

*Example report, made with the included script for a demo screen.*

## Install

Inside your project:

```
npx skills add NerdFaisal404/app-ui-audit
```

Add `-g` to have it in every project. Or copy the folder `skills/app-ui-audit` into your project's `.claude/skills/`.

## Use

Open your agent in the project and type:

```
/app-ui-audit
```

It writes a report to `ui-audit/<date>/report.html` and stops. Tick the problems you want fixed, copy the command from the bottom of the page, and paste it back:

```
fix 1, 3
```

`fix all` and `fix P0` also work. After fixing, the same screens are captured again so you can compare before and after.

To check one part only, name it: `/app-ui-audit paywall`.

## What it checks

- **Generic look:** the signs of an app nobody designed
- **Layout:** focus, spacing, alignment, safe areas, tap targets
- **Fonts:** sizes, levels, large text, language support
- **Text:** buttons, errors, empty screens, leftover placeholders
- **Color:** measured contrast, dark mode, consistent meaning
- **Components:** the same thing looks the same everywhere
- **States:** loading, empty, error, offline, very long content
- **Animation:** whether it should move at all, timing, interruption, Reduce Motion

If your original design is in the repo, it also compares the build with it.

## How it behaves

- No code changes until you choose.
- Every finding needs a screenshot or a line of code, and an exact fix. The report script refuses findings without them.
- It says what it could not check. Touch feel and real frame rate need a real phone.
- It works on your computer and uses no paid services.

## What it needs

- Python 3
- **Mobile:** a simulator or emulator, [Maestro](https://maestro.dev) and ffmpeg. The agent checks for them and asks before installing.
- **Web:** a browser the agent can control, or Playwright

Optional: [Emil Kowalski's skills](https://github.com/emilkowalski/skills). When `ui-research`, `improve-animations` or `learn-taste` are installed, the audit uses them. The motion limits in the checklist follow the ideas in that repo.

Report labels come in English and Bangla. The findings are written in whatever language you use with your agent.

## License

MIT
