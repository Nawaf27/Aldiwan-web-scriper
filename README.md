# 📜 AlDiwan Poems Scraper | أداة سحب دواوين موقع الديوان

A Python web scraper built using **DrissionPage** to automatically extract poetry collections (Diwans) from [AlDiwan](https://www.aldiwan.net/) and save them into structured CSV files.

أداة بايثون لاستخراج كامل دواوين الشعراء تلقائياً من موقع [الديوان](https://www.aldiwan.net/) وتصديرها إلى ملفات CSV منظمة ومستقلة لكل شاعر.

---

## 🌟 Features / المميزات

* **Multiple Input Formats:** Search using Arabic Name (e.g. `كعب بن زهير`), English Handle (`@poet-kaab-bin-zuhair`), or Direct URL.  
  *(تعدد خيارات البحث: إمكانية البحث باسم الشاعر العربي، المعرف الإنجليزي، أو الرابط المباشر).*
* **Dynamic Pagination & Infinite Scroll:** Automatically clicks "More" and handles pagination to retrieve 100% of the poet's poems.  
  *(سحب ديناميكي كامل: التعامل التلقائي مع التمرير اللانهائي وصفحات الموقع لجلب كافّة القصائد).*
* **Accurate Verse Formatting:** Correctly pairs poem stanzas (الصدر والعجز) into single lines without duplicate verses.  
  *(تنسيق دقيق للأبيات: دمج شطري البيت في سطر واحد بدقة ومنع التكرار).*
* **Rate-Limit & Anti-Bot Protection:** Includes dynamic delays to handle protection screens and prevent HTTP 429 errors.  
  *(تخطي الحظر: ممهلات زمنية ذكية للتعامل مع شاشات الحماية وتجنب الحظر).*
* **Clean CSV Output:** Exports a separate UTF-8 encoded CSV file for each poet.  
  *(تصدير منظم: حفظ ديوان كل شاعر في ملف CSV مستقل يدعم اللغة العربية بكفاءة).*

---

## 🛠️ Installation / التثبيت

1. **Clone the repository / انسخ المستودع:**
   ```bash
   git clone [https://github.com/Nawaf27/Aldiwan-web-scriper.git](https://github.com/Nawaf27/Aldiwan-web-scriper.git)
   cd Aldiwan-web-scriper
