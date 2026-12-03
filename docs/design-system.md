# Design System — Colorimetry Inference (Brutalist × Galenic)

A brutalist UI system built on the Galenic Systems palette and type (source: `galenic.systems` stylesheet, 2026-12-03).

The Galenic site uses glassy cards, blur, 12px radii and soft shadows. This system keeps the **colors and fonts** and drops the polish. It uses hard edges, thick borders, offset shadows with no blur, a visible grid and raw data.

## 1. Principles

1. **Structure is visible.** Borders, grid lines and labels show the layout. Nothing floats.
2. **No decoration that doesn't carry information.** No gradients, blur, glow, rounded corners or soft shadows.
3. **Data is the hero.** Inputs and the prediction value are large and set in monospace.
4. **Color means something.** Each accent has one job (§2.2). Don't use accents as decoration.
5. **Fast and plain.** No animations other than state changes. Use only the small brand and research-partner marks.

## 2. Color

### 2.1 Palette (from galenic.systems)

| Token              | Hex       | RGB triplet     | Source on site                    |
| ------------------ | --------- | --------------- | --------------------------------- |
| `--g-deep`         | `#050510` | `5, 5, 16`      | `--deep-bg`, page background      |
| `--g-white`        | `#FFFFFF` | `255, 255, 255` | body text                         |
| `--g-text-soft`    | `#E0E0E0` | `224, 224, 224` | `--text-color`                    |
| `--g-blue`         | `#0078FF` | `0, 120, 255`   | `--primary-accent`, h2, buttons   |
| `--g-green`        | `#8BC63D` | `139, 198, 61`  | `--secondary-accent`, h3, hover   |
| `--g-teal`         | `#14B4C8` | `20, 180, 200`  | `--teal-accent`, section labels   |
| `--g-sky`          | `#8BC6FF` | `139, 198, 255` | links                             |
| `--g-amber`        | `#F59E0B` | `245, 158, 11`  | status badge                      |
| `--g-purple`       | `#A78BFA` | `167, 139, 250` | status badge                      |
| `--g-gray`         | `#6B7280` | `107, 114, 128` | status badge (muted)              |
| `--g-red`          | `#FF0033` | `255, 0, 51`    | error                             |

### 2.2 Semantic roles

| Role                   | Token          | Use                                              |
| ---------------------- | -------------- | ------------------------------------------------ |
| Background             | `--g-background` | Light page background (`#F4F6F8`), flat with no gradient. |
| Surface                | `--g-white`    | Panels and controls.                              |
| Text                   | `--g-deep`     | Main text and structural borders.                 |
| Text, secondary        | `--g-ink-soft` | Helper text and footer.                           |
| Primary action         | `--g-blue`     | Predict button fill; use deep text on it.          |
| Result / success       | `--g-green`    | Result border; `--g-green-ink` for the value.      |
| Label / section        | `--g-teal`     | Badge fill; `--g-teal-ink` for field labels.       |
| Link                   | `--g-blue-ink` | Links on light surfaces.                           |
| Warning                | `--g-amber`    | Reserved. No warnings in the MVP.                |
| Error                  | `--g-red`      | Error border; `--g-red-ink` for error text.        |
| Disabled               | `--g-gray`     | Disabled options and borders only. Never use it for text people must read (§8). |
| Info / experimental    | `--g-purple`   | Reserved. Use it for an "experimental model" tag. |

Use darker ink variants for accent-colored text on light surfaces so normal text remains readable:

| Token | Hex |
| ----- | --- |
| `--g-ink-soft` | `#414958` |
| `--g-blue-ink` | `#005BBD` |
| `--g-green-ink` | `#426A12` |
| `--g-teal-ink` | `#08717D` |
| `--g-red-ink` | `#C70029` |

### 2.3 Rules

- Text that sits on a filled accent (button, badge, inverted panel) is `--g-deep`, not white.
- No alpha tints, so no `rgba(…, .15)` backgrounds. Use a solid fill or nothing.
- At most two accent colors in one view, plus red when there is an error.

## 3. Typography

| Token          | Family                                   | Use                                     |
| -------------- | ---------------------------------------- | --------------------------------------- |
| `--f-display`  | `"Space Grotesk", sans-serif`            | Headings and the app title (from the site). |
| `--f-body`     | `"Inter", Helvetica, Arial, sans-serif`  | Body and UI text (from the site).       |
| `--f-mono`     | `"Space Mono", ui-monospace, monospace`  | RGB inputs, prediction value, code. Added for this app; same family as Space Grotesk. |

Google Fonts:

```html
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;600&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
```

### 3.1 Scale

Base size 16px. Line height 1.2 for display text and 1.5 for body text.

| Token         | Size   | Family      | Weight | Case / tracking            | Use                       |
| ------------- | ------ | ----------- | ------ | -------------------------- | ------------------------- |
| `--t-hero`    | 64px   | mono        | 700    | tabular-nums               | Prediction value          |
| `--t-h1`      | 40px   | display     | 700    | UPPERCASE, `-0.02em`       | App title                 |
| `--t-h2`      | 24px   | display     | 700    | UPPERCASE, `-0.01em`       | Panel titles              |
| `--t-input`   | 32px   | mono        | 700    | tabular-nums               | R / G / B inputs          |
| `--t-body`    | 16px   | body        | 400    | none                       | Body text                 |
| `--t-label`   | 12px   | body        | 600    | UPPERCASE, `0.2em`         | Field and section labels (the site's `.section-label`) |
| `--t-small`   | 12px   | body        | 400    | none                       | Helper text, footer       |

All numbers are set in mono with `font-variant-numeric: tabular-nums`.

## 4. Space and layout

- The spacing unit is **8px**. Tokens: `--s-1: 8px`, `--s-2: 16px`, `--s-3: 24px`, `--s-4: 32px`, `--s-6: 48px`, `--s-8: 64px`.
- The content column has `max-width: 900px`, matching the site, with `--s-3` side padding.
- The layout is a single column of stacked panels. Panels touch each other and share a border; they are not floating cards with gaps.
- The R, G and B inputs plus the swatch sit in a 4-column grid on desktop and a 2×2 grid below 600px.

## 5. Borders, corners and shadows

| Token        | Value                      | Use                               |
| ------------ | -------------------------- | --------------------------------- |
| `--b-thin`   | `2px solid var(--g-deep)`  | Inputs, inner dividers            |
| `--b-thick`  | `4px solid var(--g-deep)` | Panels, page frame                |
| `--radius`   | `0`                        | Everywhere, with no exceptions    |
| `--shadow`   | `6px 6px 0 0 <color>`      | Buttons and the result panel. Hard offset, no blur. |

The shadow color matches the element's role: blue for the primary button, green for the result and red for an error.

## 6. Components

### 6.1 App header

- `COLORIMETRY INFERENCE` in `--t-h1`, left-aligned.
- Galenic, Universitas Padjadjaran, and Faculty of Pharmacy marks grouped together on the right, with compact sizing.
- `--b-thick` bottom border.

### 6.2 Label

`--t-label`, teal, placed above its control, never used as a placeholder. Example: `MODEL`, `RED`, `GREEN`, `BLUE`.

### 6.3 Select (model)

- Full width, white fill, `--g-deep` text and border, 0 radius, 48px tall.
- Custom chevron: a solid white triangle drawn with CSS. Hide the native arrow with `appearance: none`.
- A disabled option shows the reason after the label: `Lead (Pb) — unavailable: not fitted`.

### 6.4 Number input (R, G, B)

- `--t-input` mono, right-aligned, `--b-thin` border, 64px tall.
- `type="number" min="0" max="255" step="0.01" inputmode="decimal"`. Values display with 2 decimals once the input loses focus (`180.92`, `85.00`).
- Below each input, a 4px bar in the channel's pure color whose width is `value/255`. It shows how much of each channel is in the color.
- Hide the native number spinners.

### 6.5 Swatch

- A square the same height as the inputs, with a `--b-thick` border and `background: rgb(r,g,b)`.
- Below it, the hex value in mono `--t-small`, with each channel rounded to the nearest integer, e.g. `#B555C9`. The hex is only a preview; the model always receives the exact decimal values.

### 6.6 Button

| Variant   | Fill        | Text       | Border                    | Shadow           |
| --------- | ----------- | ---------- | ------------------------- | ---------------- |
| Primary   | `--g-blue`  | `--g-deep` | `--b-thin` in `--g-deep`  | `6px 6px 0 --g-deep`|
| Secondary | transparent | `--g-white`| `--b-thin` white          | none             |

- Text in `--t-label` style (uppercase, `0.2em` tracking), 48px tall, `0 var(--s-3)` padding.
- **Hover:** fill changes to `--g-green`, matching the site's hover color.
- **Active:** `transform: translate(6px, 6px)` and `box-shadow: none`, so the button looks pressed into its shadow.
- **Disabled:** `--g-gray` border, transparent fill, `--g-gray` text and no shadow.

### 6.7 Result panel

- `--b-thick` green border with a green `--shadow`.
- Top row: the model tag (§6.8) and `PREDICTED CONCENTRATION` in `--t-label`.
- Value in `--t-hero` `--g-green-ink`, with the unit in `--t-h2` `--g-deep` next to it: `1.234 ppm`.
- Footer row in `--t-small` soft text: `R 180.92 · G 85.00 · B 200.50`.
- **Empty state:** a gray dashed `--b-thin` border with the text `ENTER R, G, B TO PREDICT`.
- **Loading state:** the value is replaced by a blinking block cursor `█` (steps animation, 1s). No spinner.

### 6.8 Tag / badge

- A solid fill in the role color, `--g-deep` text, `--t-label` style, `2px 8px` padding, 0 radius.
- Fe → teal, Pb → amber. `UNAVAILABLE` → gray outline with gray text.

### 6.9 Error

- Inline, directly under the control that caused it, or in place of the result panel.
- `--b-thin` red border and `--g-red-ink` text prefixed with `ERROR:` in mono. Example: `ERROR: B must be 0–255 with at most 2 decimals`.
- An input that fails validation gets a red border.

### 6.10 Footer

`--b-thin` top border, `--t-small` soft text, with the model filename and sklearn version.

## 7. Interaction and motion

- Transitions: none, or `0ms`. State changes take effect immediately.
- The only animations are the loading cursor blink and the press offset on buttons.
- Respect `prefers-reduced-motion` by turning off the blink.
- **Focus:** `outline: 4px solid var(--g-teal); outline-offset: 2px` on every interactive element. Never remove it.

## 8. Accessibility

Contrast against the light background `#F4F6F8`:

| Foreground | Ratio  | Normal text | Notes                                       |
| ---------- | ------ | ----------- | ------------------------------------------- |
| `--g-deep` (`#050510`) | 18.7:1 | ✅ | Main text and structural borders. |
| `--g-ink-soft` (`#414958`) | 8.4:1 | ✅ | Secondary text. |
| `--g-blue-ink` (`#005BBD`) | 6.0:1 | ✅ | Links and headings. |
| `--g-green-ink` (`#426A12`) | 5.9:1 | ✅ | Prediction value. |
| `--g-teal-ink` (`#08717D`) | 5.3:1 | ✅ | Field labels. |
| `--g-red-ink` (`#C70029`) | 5.6:1 | ✅ | Always paired with an `ERROR:` prefix. |
| `--g-gray` (`#6B7280`) | 4.5:1 | ✅ | Disabled elements and borders. |

- Every input has a `<label for>`.
- The result region has `aria-live="polite"`, so screen readers announce new predictions.
- Errors are linked to their inputs with `aria-describedby`.
- Color is never the only signal; it always comes with text.

## 9. CSS tokens

```css
:root {
  /* color */
  --g-deep: #050510;
  --g-white: #ffffff;
  --g-text-soft: #e0e0e0;
  --g-blue: #0078ff;
  --g-green: #8bc63d;
  --g-teal: #14b4c8;
  --g-sky: #8bc6ff;
  --g-amber: #f59e0b;
  --g-purple: #a78bfa;
  --g-gray: #6b7280;
  --g-red: #ff0033;
  --g-background: #f4f6f8;
  --g-surface: #ffffff;
  --g-ink-soft: #414958;
  --g-blue-ink: #005bbd;
  --g-green-ink: #426a12;
  --g-teal-ink: #08717d;
  --g-red-ink: #c70029;

  /* type */
  --f-display: "Space Grotesk", sans-serif;
  --f-body: "Inter", Helvetica, Arial, sans-serif;
  --f-mono: "Space Mono", ui-monospace, monospace;

  /* space */
  --s-1: 8px; --s-2: 16px; --s-3: 24px; --s-4: 32px; --s-6: 48px; --s-8: 64px;

  /* structure */
  --b-thin: 2px solid var(--g-deep);
  --b-thick: 4px solid var(--g-deep);
  --radius: 0;
  --shadow-off: 6px;
}

*, *::before, *::after { box-sizing: border-box; border-radius: 0; }

body {
  margin: 0;
  background: var(--g-background);
  color: var(--g-deep);
  font: 400 16px/1.5 var(--f-body);
}

:focus-visible { outline: 4px solid var(--g-teal); outline-offset: 2px; }
```

## 10. Don'ts

- ❌ `border-radius` above 0
- ❌ `backdrop-filter`, `filter: blur`, or `text-shadow`
- ❌ Gradients, including the site's radial teal glow
- ❌ Shadows with blur
- ❌ Translucent `rgba` fills
- ❌ Placeholder text used as a label
- ❌ Spinners or skeleton loaders
- ❌ More than two accent colors in one view, not counting the error color
