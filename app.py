import streamlit as st
import requests
from qbittorrentapi import Client
st.set_page_config(page_title="الموسوعه المباشره", page_icon="​🍿")
# 1. إعداد qBittorrent (تأكد أن البرنامج مفتوح)
def get_qb_client():
    try:
        # المكتبة الجديدة بتستخدم qbittorrentapi
        qb = Client(host='http://127.0.0.1', port=8080, username='admin', password='password')
        qb.auth_log_in()
        return qb
    except:
        return None

# 2. محرك بحث تورنت مباشر (بدون الحاجة لمواقع أفلام محجوبة)
def search_torrents(query):
    # استخدام API عالمي مفتوح للبحث عن التورنت مباشرة
    url = f"https://apibay.org/q.php?q={query}&cat=200" # cat=200 للأفلام
    try:
        response = requests.get(url, timeout=10)
        results = response.json()
        
        torrents = []
        for r in results:
            # فلترة النتائج للجودات العالية فقط
            if '1080p' in r['name'].lower() or '720p' in r['name'].lower():
                magnet = f"magnet:?xt=urn:btih:{r['info_hash']}&dn={r['name']}"
                torrents.append({"name": r['name'], "magnet": magnet})
        return torrents[:5]
    except:
        return []

# --- الواجهة ---
st.title("🎥 نظام تحميل الأفلام المباشر")
query = st.text_input("اسم الفيلم:")

if query:
    with st.spinner("جاري البحث في قاعدة بيانات التورنت..."):
        results = search_torrents(query)
        
    if results:
        for res in results:
            st.write(f"**{res['name']}**")
            if st.button(f"تحميل {res['name'][:20]}...", key=res['magnet']):
                qb = get_qb_client()
                if qb:
                    qb.download_from_link(res['magnet'])
                    st.success("تم إرسال الرابط للبرنامج!")
                else:
                    st.error("تأكد من فتح qBittorrent وضبط الـ Web UI.")
    else:
        st.warning("لم يتم العثور على نتائج، جرب اسماً آخر.")