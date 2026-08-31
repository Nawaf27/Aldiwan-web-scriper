import csv
import time
import random
import os
import re
from DrissionPage import ChromiumPage

def handle_protection(page):
    """Check and bypass anti-bot protection or 429 errors."""
    for _ in range(5):
        title = page.title.lower() if page.title else ""
        html = page.html if page.html else ""
        
        if "just a moment" in title or "429" in title or "تمهّل في السير" in html or "verifying you are human" in html:
            print("⏳ Protection detected... Waiting ...")
            time.sleep(30)
            page.refresh()
        else:
            break

def sanitize_filename(name):
    """Clean the poet name to create a safe CSV filename."""
    name = re.sub(r'[\\/*?:"<>|]', "", name)
    name = name.strip().replace(" ", "_").replace("-", "_")
    return name
import time

import time

import time

def get_poet_url_by_name(page, user_input):
    if user_input.startswith(('http://', 'https://')):
        return user_input

    print(f"🔍 Searching for poet: '{user_input}' on AlDiwan...")
    page.get('https://www.aldiwan.net/')
    handle_protection(page)

    # 1. العثور على مربع البحث
    search_input = (
        page.ele('css:.g-search input') 
        or page.ele('css:form.aa-Form input') 
        or page.ele('css:.aa-Input')
    )

    if not search_input:
        print("❌ لم يتم العثور على حقل البحث.")
        return None

    # 2. كتابة الاسم وتشغيل عملية البحث
    search_input.click(by_js=True)
    search_input.clear()
    page.run_js('arguments[0].value = arguments[1];', search_input, user_input)
    page.run_js('arguments[0].dispatchEvent(new Event("input", { bubbles: true }));', search_input)

    # 3. انتظار ظهور نافذة البحث التفاعلية
    time.sleep(2.5)

    # 4. تحديد عنصر "نافذة النتائج" فقط لتجاهل بقية روابط الصفحة الرئيسية
    search_panel = (
        page.ele('css:div[class*="aa-Panel"]') 
        or page.ele('css:div[class*="aa-Dropdown"]') 
        or page.ele('css:.aa-Autocomplete')
    )

    if search_panel:
        # التقاط أول رابط شاعر يظهر داخل نافذة البحث مباشرة
        first_poet = search_panel.ele('css:a[href*="cat-poet-"]')
        
        if first_poet:
            href = first_poet.attr('href') or ''
            poet_name = first_poet.text.strip()
            full_url = href if href.startswith('http') else f"https://www.aldiwan.net/{href.lstrip('/')}"

            print(f"✅ Selected first poet result: '{poet_name}'")
            print(f"🔗 Target URL: {full_url}")

            page.get(full_url)
            return full_url

    print("❌ لم يتم العثور على أي شاعر داخل نتائج البحث.")
    return None


def fetch_all_poem_links_dynamically(page, base_url):
    """Scrape all poem links dynamically using scroll, 'More' button, and pagination."""
    print(f"🌐 Opening poet page and collecting poems: {base_url}")
    page.get(base_url)
    handle_protection(page)
    
    poem_links = []
    last_count = 0
    no_change_attempts = 0

    while no_change_attempts < 3:
        page.scroll.to_bottom()
        time.sleep(2.0)

        try:
            more_btn = page.ele('text:المزيد') or page.ele('text:عرض المزيد') or page.ele('css:.btn-more')
            if more_btn and more_btn.states.is_displayed:
                more_btn.click()
                print("🔄 Clicked 'More' button...")
                time.sleep(2.5)
        except Exception:
            pass

        links = page.eles('tag:a')
        for a in links:
            try:
                href = a.attr('href') or ''
                title = a.text.strip()
                if 'poem' in href and href.endswith('.html') and title:
                    poem_url = href if href.startswith('http') else f"https://www.aldiwan.net/{href.lstrip('/')}"
                    if poem_url not in [p['url'] for p in poem_links]:
                        poem_links.append({'title': title, 'url': poem_url})
            except Exception:
                continue

        current_count = len(poem_links)
        print(f"📌 Poems discovered so far: {current_count}")

        if current_count == last_count:
            no_change_attempts += 1
        else:
            no_change_attempts = 0
            last_count = current_count

    empty_page_count = 0
    for page_num in range(2, 25):
        page_url = f"{base_url}?page={page_num}"
        page.get(page_url)
        handle_protection(page)
        page.scroll.to_bottom()
        time.sleep(2.0)

        links = page.eles('tag:a')
        new_added = 0
        for a in links:
            try:
                href = a.attr('href') or ''
                title = a.text.strip()
                if 'poem' in href and href.endswith('.html') and title:
                    poem_url = href if href.startswith('http') else f"https://www.aldiwan.net/{href.lstrip('/')}"
                    if poem_url not in [p['url'] for p in poem_links]:
                        poem_links.append({'title': title, 'url': poem_url})
                        new_added += 1
            except Exception:
                continue

        print(f"📌 Added {new_added} new poems from page [{page_num}] | Total: {len(poem_links)}")

        if new_added == 0:
            empty_page_count += 1
            if empty_page_count >= 5:
                print("✅ Reached the end of available pages.")
                break
        else:
            empty_page_count = 0

    return poem_links

def scrape_poet(user_input):
    page = ChromiumPage()
    
    base_url = get_poet_url_by_name(page, user_input)
    if not base_url:
        print("⚠️ Poet not found. Please provide the direct link or English handle.")
        return

    poet_slug = base_url.rstrip('/').split('/')[-1].replace('cat-poet-', '')
    clean_name = sanitize_filename(poet_slug)
    output_file = f"{clean_name}_poems.csv"
    print(f"📁 Output CSV file: {output_file}")

    poem_links = fetch_all_poem_links_dynamically(page, base_url)
    print(f"\n🎉 Total discovered poems: {len(poem_links)}")

    if not poem_links:
        print("❌ No poems found!")
        return

    print(f"📥 Extracting verses and saving to {output_file}...\n")

    processed_titles = set()
    if os.path.exists(output_file):
        try:
            with open(output_file, mode='r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if 'عنوان القصيدة' in row:
                        processed_titles.add(row['عنوان القصيدة'])
        except Exception:
            pass

    file_exists = os.path.exists(output_file) and os.path.getsize(output_file) > 0
    with open(output_file, mode='a', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=["عنوان القصيدة", "عدد الأبيات", "القصيدة كاملة"])
        if not file_exists:
            writer.writeheader()

        count = len(processed_titles)
        bad_phrases = ["حقوق النشر", "التأليف", "المزيد عن", "أضف معلومة", "أضف شرح"]

        for idx, item in enumerate(poem_links, 1):
            if item['title'] in processed_titles:
                continue

            cleaned_verses = []
            for attempt in range(1, 4):
                try:
                    page.get(item['url'])
                    handle_protection(page)

                    time.sleep(random.uniform(3.5, 5.5))

                    # Target verse container elements (div.bet) to prevent hemistich duplication
                    bet_elements = page.eles('css:#poem_content div.bet') or page.eles('css:div.bet')

                    if bet_elements:
                        verses = []
                        for bet in bet_elements:
                            h3_list = bet.eles('tag:h3')
                            if len(h3_list) >= 2:
                                verse_str = f"{h3_list[0].text.strip()} ... {h3_list[1].text.strip()}"
                            elif len(h3_list) == 1:
                                verse_str = h3_list[0].text.strip()
                            else:
                                verse_str = bet.text.strip().replace('\n', ' ... ')

                            if verse_str and not any(bad in verse_str for bad in bad_phrases):
                                verses.append(verse_str)
                        cleaned_verses = verses
                    else:
                        # Fallback: Pair adjacent h3 hemistichs if div.bet is absent
                        h3_elements = page.eles('css:#poem_content h3') or page.eles('css:h3')
                        raw_h3 = [e.text.strip() for e in h3_elements if e.text.strip()]
                        valid_h3 = [v for v in raw_h3 if not any(bad in v for bad in bad_phrases)]
                        
                        paired_verses = []
                        for i in range(0, len(valid_h3), 2):
                            if i + 1 < len(valid_h3):
                                paired_verses.append(f"{valid_h3[i]} ... {valid_h3[i+1]}")
                            else:
                                paired_verses.append(valid_h3[i])
                        cleaned_verses = paired_verses

                    if cleaned_verses:
                        break
                    else:
                        print(f"⚠️ Attempt ({attempt}/3): Empty verses for '{item['title']}'.. Retrying...")
                        time.sleep(6)
                except Exception as e:
                    print(f"⚠️ Error in attempt ({attempt}/3) for {item['url']}: {e}")
                    time.sleep(5)

            writer.writerow({
                "عنوان القصيدة": item['title'],
                "عدد الأبيات": len(cleaned_verses),
                "القصيدة كاملة": "\n".join(cleaned_verses)
            })
            f.flush()

            count += 1
            print(f"[{count}/{len(poem_links)}] Saved: {item['title']} ({len(cleaned_verses)} verses)")

    print(f"\n🎉 Scraping completed successfully! Saved to: {output_file}")

if __name__ == "__main__":
    url_input = input("Enter poet name (Arabic/English/@handle) or direct URL: ").strip()
    if url_input:
        scrape_poet(url_input)
    else:
        print("Please enter a valid input.")