# UX & Functional Enhancements — Bars Billiard Club

**Target:** `https://bars-billiard-saratov.ru/`  
**Reporter:** Anton Savkin | **Assigned Developer:** Dmitrii Peresypkin

---

## Summary Table

| ID | Title / Summary | Page / Component | Priority / Impact | Status |
|---|---|---|---|---|
| **ENH-01** | Remove duplicate `"Бронь"` button from the navigation bar | Navigation bar | Low | Open |
| **ENH-02** | Reorder main page sections and separate `"Tournaments"` and `"Live"` into dedicated pages | Main page & Navigation bar | Medium | Open |
| **ENH-03** | Remove `"Адреса и телефоны филиалов →"` button, `"Контакты"` button on Live page, and standalone Contacts page | Footer, Live page, Contacts page | Low | Open |
| **ENH-04** | Add input validation to Name, Last Name, and Phone fields in the Tournament message constructor | Main page — Tournament block | Medium | Open |
| **ENH-05** | Rename section with questions from `#rules` to `#faq` | Main page — Questions block | Low | Open |

---

## Detailed Enhancement Specifications

<details open>
<summary><strong>ENH-01</strong> — Remove duplicate "Бронь" button from the navigation bar</summary>

* **Page / Component:** Navigation bar
* **Priority / Impact:** Low
* **Current Behavior:** Two `"Бронь"` buttons appear in the navigation bar, and both scroll to the `"Бронь по телефону"` block.
* **Proposed Solution:** Keep the left `"Бронь"` button and remove the duplicate right button.
* **Acceptance Criteria:**
  * Only one `"Бронь"` button is visible in the navigation bar.
  * Clicking it still scrolls to the `"Бронь по телефону"` block.

![ENH-01](./assets/For-ENH-01.png)
</details>

<details open>
<summary><strong>ENH-02</strong> — Reorder main page sections and separate "Tournaments" and "Live" into dedicated pages</summary>

* **Page / Component:** Main page & Navigation bar
* **Priority / Impact:** Medium
* **Current Behavior:** The current section order on the main page and navigation bar does not match primary visitor user journeys.
* **Proposed Solution:** Reorder main page sections to `Promo > Spots > Reservation > Price > Rules > Bar > Questions > Contacts`. Move `"Tournaments"` and `"Live"` to separate pages and group their navigation links apart from the main section links in the navigation bar.
* **Acceptance Criteria:**
  * Main page sections appear in the exact order: `Promo`, `Spots`, `Reservation`, `Price`, `Rules`, `Bar`, `Questions`, `Contacts`.
  * Navigation bar groups primary section links separately from `"Tournaments"` and `"Live"`.
  * `"Tournaments"` and `"Live"` open their own pages rather than scrolling within the main page.
</details>

<details open>
<summary><strong>ENH-03</strong> — Remove "Адреса и телефоны филиалов →" button, "Контакты" button on Live page, and standalone Contacts page</summary>

* **Page / Component:** Footer, Live page, Contacts page
* **Priority / Impact:** Low
* **Current Behavior:** Clicking `"Адреса и телефоны филиалов →"` in the footer (or `"Контакты"` on the Live page) leads to a separate Contacts page containing address and phone details already present in the halls/spots and reservation sections.
* **Proposed Solution:** Remove the `"Адреса и телефоны филиалов →"` button in the footer, remove the `"Контакты"` button on the Live page, and delete the standalone Contacts page.
* **Acceptance Criteria:**
  * `"Адреса и телефоны филиалов →"` is no longer present in the footer.
  * `"Контакты"` button is no longer present on the Live page.
  * Navigating to the former Contacts page URL does not expose the removed page.

![ENH-03](./assets/For-ENH-03.png)
</details>

<details open>
<summary><strong>ENH-04</strong> — Add input validation to Name, Last Name, and Phone fields in the Tournament message constructor</summary>

* **Page / Component:** Main page — Tournament block
* **Priority / Impact:** Medium
* **Current Behavior:** Entering invalid values (e.g., `Name: выфвв%`, `Last name: выфвв%:463`, `Phone: 2345435412`) and clicking `"Скопировать сообщение"` still displays the success confirmation message without input validation.
* **Proposed Solution:** Add validation rules for Name, Last Name, and Phone before allowing copy/success feedback: allow letters (plus hyphens/spaces) in Name and Last Name, and require a valid phone format (`+7` + 10 digits or standard 11-digit format). Display `"incorrect input"` under invalid fields when validation fails.
* **Acceptance Criteria:**
  * Name and Last Name fields accept letters,
    spaces, and hyphens.
  * Name and Last Name fields reject digits
    and unsupported special characters.
  * The Phone field accepts the specified
    valid phone number formats.
  * Invalid fields display validation messages.
  * The message cannot be copied while any
    field contains invalid input.
  * Valid input allows the message to be copied
    and displays a success confirmation.

![ENH-04](./assets/For-ENH-04.png)
</details>

<details open>
<summary><strong>ENH-05</strong> — Rename section with questions from `#rules` to `#faq`</summary>

* **Page / Component:** Main page — Questions block
* **Priority / Impact:** Low
* **Current Behavior:** The FAQ section uses the misleading identifier `#rules`.
* **Proposed Solution:** Rename the section identifier to `#faq` to improve semantic clarity and maintainability.
* **Acceptance Criteria:**
  * The section uses `id="faq"`.
  * All corresponding internal navigation links are updated.
  * Navigation to the FAQ section works correctly.
  
![ENH-05](./assets/For-ENH-05.png)
</details>