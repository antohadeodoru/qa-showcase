



# Bug Reports — Bars Billiard Club

**Target:** `https://bars-billiard-saratov.ru/`  
**Environment:** Windows 11 Pro 26H2 (Build 26300.10075) | Google Chrome 158.0.8127.89 (64-bit)  
**Reporter:** Anton Savkin | **Assigned Developer:** Dmitrii Peresypkin

---

## Summary Table

| ID | Summary | Section | Severity | Priority | Status |
|---|---|---|---|---|---|
| **BUG-01** | Cursor light effect is cropped near the border of the Overview block | `#top` | Low | Low | Open |
| **BUG-02** | Expanding rule clause window shifts lower page elements down and back, causing a layout jump | `#howto` | Medium | Medium | Open |
| **BUG-03** | `"Астраханская"` club Yandex Maps links open `"Features"` tab instead of `"Overview"` across 3 sections | `#clubs`, `#call`, `#contacts` | Low | Low | Open |
| **BUG-04** | `"Telegram Александра ↗"` button opens generic Telegram welcome page instead of Alexander's profile | `#tournaments` | Medium | Medium | Open |
| **BUG-05** | `"MAX"` and `"WhatsApp"` buttons in the Tournaments block are unclickable | `#tournaments` | Medium | Medium | Open |

---

## Detailed Defect Descriptions

<details open>
<summary><strong>BUG-01</strong> — Cursor light effect is cropped near the border of the Overview block</summary>

* **URL:** `https://bars-billiard-saratov.ru/#top`
* **Severity / Priority:** Low / Low
* **Steps to Reproduce:**
  1. Open `https://bars-billiard-saratov.ru/#top`.
  2. Move the cursor near the border of the Overview block.
* **Expected Result:** The cursor light effect renders smoothly across the entire page without sharp cutoffs.
* **Actual Result:** The cursor light effect is sharply cropped at the border of the Overview block.

![BUG-01](./assets/For-BUG-01.png)
</details>

<details open>
<summary><strong>BUG-02</strong> — Expanding rule clause window shifts lower page elements down and back, causing a layout jump</summary>

* **URL:** `https://bars-billiard-saratov.ru/#howto`
* **Severity / Priority:** Medium / Medium
* **Steps to Reproduce:**
  1. Open `https://bars-billiard-saratov.ru/#howto`.
  2. Select `"Русский бильярд"` or `"Бильярдный словарик"` and wait for the auto-transition to the next rule clause.
* **Expected Result:** Smooth transition between rule clauses while surrounding UI elements remain fixed in place.
* **Actual Result:** Content height expands abruptly during transition, pushing lower UI elements down and snapping them back.
* **Notes:** Reproduces on `"Русский бильярд"` and `"Бильярдный словарик"`. Transitions on `"Пул восьмерка"` and `"Снукер"` are smooth without layout shifts.

[![BUG-02](./assets/For-BUG-02.mp4)](https://github.com/user-attachments/assets/396db231-20a2-4fcf-bf2f-fda1f3ce3d27)
</details>

<details open>
<summary><strong>BUG-03</strong> — "Астраханская" club Yandex Maps links open "Features" tab instead of "Overview" across 3 sections</summary>

* **URL:** `https://bars-billiard-saratov.ru/#clubs` (also `#call` and `#contacts`)
* **Severity / Priority:** Low / Low
* **Steps to Reproduce:**
  1. Open `https://bars-billiard-saratov.ru/#clubs` and click `"Яндекс Карты ↗"` on the `"Астраханская"` club card.
  2. Repeat for `"Как добраться ↗"` in `#call` and `"Как добраться ↗"` in `#contacts`.
* **Expected Result:** Each link opens the `"Астраханская"` club card on Yandex Maps on the default `"Overview"` tab (`https://yandex.ru/maps/org/bars/88385694092`).
* **Actual Result:** All three links redirect to `https://yandex.ru/maps/-/CXe8eZN5`, which opens the `"Features"` tab directly.
* **Notes:** Replace `href="https://yandex.ru/maps/-/CXe8eZN5"` with `href="https://yandex.ru/maps/org/bars/88385694092"`.

![BUG-03 1](./assets/For-BUG-03_1.png)
![BUG-03 2](./assets/For-BUG-03_2.png)
</details>

<details open>
<summary><strong>BUG-04</strong> — "Telegram Александра ↗" button opens generic Telegram welcome page instead of Alexander's profile</summary>

* **URL:** `https://bars-billiard-saratov.ru/#tournaments`
* **Severity / Priority:** Medium / Medium
* **Steps to Reproduce:**
  1. Open `https://bars-billiard-saratov.ru/#tournaments`.
  2. Click `"Telegram Александра ↗"`.
* **Expected Result:** Opens Alexander's Telegram chat/profile.
* **Actual Result:** Redirects to the generic Telegram welcome/landing page.
* **Notes:** Likely caused by a non-existent username in the `href` link or Telegram account privacy settings.

![BUG-04](./assets/For-BUG-04.png)
</details>

<details open>
<summary><strong>BUG-05</strong> — "MAX" and "WhatsApp" buttons in the Tournaments block are unclickable</summary>

* **URL:** `https://bars-billiard-saratov.ru/#tournaments`
* **Severity / Priority:** Medium / Medium
* **Steps to Reproduce:**
  1. Open `https://bars-billiard-saratov.ru/#tournaments`.
  2. Click on the `"MAX"` and `"WhatsApp"` buttons.
* **Expected Result:** Clicking `"MAX"` or `"WhatsApp"` opens the corresponding messenger chat/page.
* **Actual Result:** Neither button responds to clicks.
* **Notes:** Elements are rendered as static `<span>` tags without wrapping `<a>` anchor tags:
  ```html
  <span class="m">MAX</span>
  <span class="m">WhatsApp</span>
