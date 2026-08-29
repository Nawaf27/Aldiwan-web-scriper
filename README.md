# 📜 AlDiwan Poems Scraper

A robust Python web scraper built using **DrissionPage** to automatically extract complete poetry collections (Diwans) from the [AlDiwan](https://www.aldiwan.net/) website and export them into structured CSV files.

---

## ✨ Features

* **Flexible Input:** Search for any poet using their Arabic Name (e.g., `كعب بن زهير`), English Handle (e.g., `@poet-kaab-bin-zuhair` or `kaab-bin-zuhair`), or Direct URL.
* **Dynamic Scraping:** Handles infinite scroll (`More` button) and multi-page pagination automatically to ensure 100% poem retrieval.
* **Accurate Verse Extraction:** Correctly pairs stanzas (*Hemistichs / الصدر والعجز*) into a single line while preventing duplicated verses.
* **Anti-Bot & Rate-Limit Handling:** Smart retry mechanisms and dynamic delays to bypass protection screens and handle HTTP `429 Too Many Requests` errors.
* **Isolated Data Output:** Automatically generates a separate, clean UTF-8 encoded CSV file for each poet.

---

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Nawaf27/Aldiwan-web-scriper.git](https://github.com/Nawaf27/Aldiwan-web-scriper.git)
   cd Aldiwan-web-scriper
