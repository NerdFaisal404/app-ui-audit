# Checklist

Go through these in order. The numbers are starting points for phone apps; for a web project, also use the list in WEB.md. If the project's DESIGN.md says otherwise, DESIGN.md wins, except for the items marked **floor**.

## 1. Does it look generic?

These are the common signs of an app nobody designed. One is fine. Three on the same screen is a P1.

- The same card everywhere: rounded corners, soft shadow, an icon in a tinted circle, a title, a grey line
- Purple-to-blue gradients, glows or glass effects with no reason in the brand
- Emoji used as icons, or icons from different sets with different line weights
- Everything centred, so nothing leads the eye
- Three equal stat boxes at the top of Home that nobody asked for
- Pills and badges on everything
- Framework defaults left alone: the default Material seed colour, default app bar, Roboto on iOS
- Website habits: hamburger menu for 3 to 5 main sections, footer links, tiny text links as main actions
- Every element fades or slides in each time the screen opens
- Nothing on the screen that belongs only to this app

For each one, the fix must say what replaces it, using this app's own subject. "Remove the gradient" is half a fix.

## 2. Layout and spacing

- One clear focus per screen. Blur your view of the screenshot: the main thing should still stand out.
- Spacing comes from one scale (for example 4, 8, 12, 16, 24, 32). Collect the values used in code; stray 13s and 18s are a finding.
- Side margins are the same on every screen, usually 16 to 24.
- Space inside a group is smaller than space between groups.
- Text, icons and cards line up on the same edges.
- **Floor:** nothing sits under the notch, Dynamic Island, home indicator, navigation bar or keyboard.
- **Floor:** tap targets are at least 44×44pt on iOS and 48×48dp on Android. A small icon can have a larger invisible target.
- The main action is within thumb reach. Destructive actions are not next to common ones.
- The end of a scrolling list clears the tab bar and floating buttons.
- Inner corner radius is smaller than the outer one: outer radius minus the padding between them.

## 3. Typography

- At most two font families. Count the distinct sizes used in code: more than about seven usually means no scale.
- Size and weight show clear levels. If title, subtitle and body are all similar, that is a P1.
- Body text is about 17pt on iOS and 16sp on Android. **Floor:** nothing below 11.
- Line height is about 1.4 to 1.5 for body text and 1.1 to 1.25 for large titles.
- Large titles can have slightly tight letter spacing. Body text has none added.
- Numbers that change in place (timers, counters, prices) use fixed-width digits.
- No heading leaves one lonely word on its last line where a small change would fix it.
- **Floor:** at large text size nothing is cut off, overlaps or disappears. Text grows and the layout moves to fit.
- The font really contains the languages the app supports. Look for mixed fallback fonts and boxes.
- Bangla, Arabic, Hindi and Thai need more line height, and no added letter spacing, because it breaks joined letters. No all-caps styling logic on them.
- The font licence allows use inside an app.

## 4. Color

- One main accent, used for actions and the selected state. If everything is accent-coloured, nothing is.
- **Floor:** contrast is at least 4.5:1 for normal text and 3:1 for large text, icons and control outlines. Measure it. Light grey hint text is the usual failure.
- Text over photos or gradients is readable at the worst spot, not the average one.
- Greys lean slightly towards the brand's warmth or coolness and all lean the same way.
- Dark mode is designed, not inverted: dark grey surfaces, raised surfaces slightly lighter, accents a little softer, no pure-white blocks, and logos and images still visible.
- Red, green and amber keep one meaning. Color is never the only signal.
- Colours come from theme tokens. Raw hex values scattered in widgets are a finding.

## 5. Text

- Buttons say what happens: "Save entry", not "Submit" or "OK".
- One name per thing. A "log" on one screen is not an "entry" on the next.
- No marketing filler inside the app: "Unlock your potential", "Seamless", "Elevate", "Supercharge".
- Errors say what happened and what to do next. No codes, no blame.
- Empty screens say what will be here and offer the first step.
- No leftover placeholder text, invented statistics or fake reviews.
- Spelling, capitalisation and punctuation are consistent. Plurals work: "1 day", "2 days".
- Dates, times, numbers and prices follow the user's region.
- Paywall: price, period, trial length and how to cancel are easy to see and match the store product. Restore and close are easy to find.

## 6. Components and platform

- The same component looks the same everywhere. Compare every primary button, every card and every top bar side by side.
- Icons come from one set, with one line weight and matching optical size.
- Navigation follows the platform: tab bar for main sections, edge swipe back on iOS, system back on Android.
- Pickers, switches, share and permission dialogs are the system's, or behave exactly like them.
- Permission prompts appear when the feature is used, not at launch.
- Images are sharp at 3x and never stretched.
- Every tappable control has a readable accessibility label.
- Children's apps: larger targets (about 60 or more), the main task works without reading, and purchases and outside links sit behind a parent gate.

## 7. States

- Loading, empty, error, offline, one item and many items all exist and are designed.
- Loading placeholders match the shape of what arrives, so nothing jumps.
- Every action answers immediately: pressed state, progress, then result.
- Controls that are unavailable look unavailable, and the user can find out why.
- Long names and big numbers wrap or shorten on purpose. Nothing pushes a button off the screen.
- Closing and reopening the app does not lose typed text.
- Delete can be undone or is confirmed.

## 8. Motion

Decide first whether it should move at all.

| How often the user sees it | Motion |
| --- | --- |
| Constantly: typing, switching tabs, core taps | None, or only a quick pressed state |
| Often: list items, toggles | Very small and fast |
| Sometimes: sheets, dialogs, messages | Normal |
| Rarely: onboarding, a finished streak, success | Room for something memorable |

- Pressed state is instant: scale to about 0.97 or a highlight, 100 to 160ms.
- Most UI motion is under 300ms. Sheets and dialogs can take up to about 500ms. Leaving is a little faster than entering.
- Entering and leaving use an ease-out curve. Ease-in at the start feels slow.
- Things do not appear from zero size. Start around 0.95 with a fade.
- Motion can be interrupted: tap twice quickly, or go back halfway. Nothing should jump, restart or ignore the tap. In Flutter, `controller.forward(from: 0)` on something the user can toggle is the usual cause; implicit animations and springs carry on from where they are.
- Things come from where they were triggered and go back there.
- Only one thing leads. If everything moves, nothing is noticed.
- Durations and curves come from shared constants.
- **Floor:** Reduce Motion is respected. Movement goes, simple fades stay. Flutter: `MediaQuery.disableAnimationsOf(context)`. SwiftUI: `accessibilityReduceMotion`. Compose: check the animator duration scale.
- Haptics mark meaningful moments, not every tap.

## 9. First and last impressions

- App icon, splash and first screen look like the same product. No white flash between them.
- The first useful thing happens before any sign-up or paywall, if the product allows it.
- Store screenshots match what the app looks like now.
