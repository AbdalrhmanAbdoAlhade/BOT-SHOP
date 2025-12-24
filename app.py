import gradio as gr
import requests

# إعدادات API - رابط API الحقيقي (ثابت الآن)
API_URL = "https://api.alahrm.com/api"

def search_products(query):
    """البحث عن المنتجات في API"""
    try:
        search_url = f"{API_URL.rstrip('/')}/products"
        params = {}
        
        if query and query.strip():
            params["search"] = query.strip()
        
        response = requests.get(search_url, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            # معالجة البيانات بطرق مختلفة حسب الهيكل
            if isinstance(data, list):
                products = data
            elif isinstance(data, dict):
                if 'data' in data:
                    products = data['data'] if isinstance(data['data'], list) else [data['data']]
                elif 'products' in data:
                    products = data['products'] if isinstance(data['products'], list) else [data['products']]
                else:
                    products = [data]
            else:
                products = []
            
            if not isinstance(products, list):
                products = [products] if products else []
            
            if products and len(products) > 0:
                result = f"## 🔍 نتائج البحث عن '{query}'\n\n"
                products_to_show = products[:5] if isinstance(products, list) else []
                
                for idx, product in enumerate(products_to_show, 1):
                    name = product.get('name', product.get('title', 'منتج بدون اسم'))
                    price = product.get('price_eg', product.get('price', product.get('price_ar', 0)))
                    desc = product.get('description', '')[:100]
                    
                    result += f"### {idx}. {name}\n"
                    result += f"💰 **السعر:** {price} جنيه\n"
                    if desc:
                        result += f"📝 {desc}...\n"
                    
                    if product.get('discount'):
                        result += f"🎁 **خصم:** {product.get('discount')}%\n"
                    
                    if product.get('quantity'):
                        result += f"📦 **الكمية المتاحة:** {product.get('quantity')}\n"
                    
                    result += "---\n"
                return result
            else:
                return f"❌ لا توجد منتجات تطابق '{query}'"
        else:
            return f"⚠️ عذراً، حدث خطأ في البحث. الرجاء المحاولة مرة أخرى."
            
    except requests.exceptions.RequestException:
        return f"🔌 تعذر الاتصال بالخادم. الرجاء المحاولة لاحقاً."
    except Exception:
        return f"⚡ حدث خطأ غير متوقع. الرجاء المحاولة مرة أخرى."

def get_services():
    """الحصول على الخدمات"""
    try:
        services_url = f"{API_URL.rstrip('/')}/services"
        response = requests.get(services_url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            if isinstance(data, list):
                services = data
            elif isinstance(data, dict):
                if 'data' in data:
                    services = data['data'] if isinstance(data['data'], list) else [data['data']]
                else:
                    services = [data] if data else []
            else:
                services = []
            
            if not isinstance(services, list):
                services = [services] if services else []
            
            if services and len(services) > 0:
                result = "## 🔧 الخدمات المتاحة\n\n"
                services_to_show = services[:10] if isinstance(services, list) else []
                
                for service in services_to_show:
                    name = service.get('name', 'خدمة بدون اسم')
                    desc = service.get('description', '')[:150]
                    active = "✅ مفعل" if service.get('is_active', 1) else "⭕ غير مفعل"
                    
                    result += f"### {name}\n"
                    result += f"{active}\n"
                    if desc:
                        result += f"{desc}\n"
                    result += "---\n"
                return result
            else:
                return "📭 لا توجد خدمات متاحة حالياً"
        else:
            return "⚠️ تعذر جلب الخدمات حالياً. الرجاء المحاولة لاحقاً."
            
    except Exception:
        return "⚡ حدث خطأ في جلب الخدمات. الرجاء المحاولة مرة أخرى."

def get_offers():
    """الحصول على العروض"""
    try:
        offers_url = f"{API_URL.rstrip('/')}/offer-banners"
        response = requests.get(offers_url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            if isinstance(data, list):
                offers = data
            elif isinstance(data, dict):
                if 'data' in data:
                    offers = data['data'] if isinstance(data['data'], list) else [data['data']]
                else:
                    offers = [data] if data else []
            else:
                offers = []
            
            if not isinstance(offers, list):
                offers = [offers] if offers else []
            
            if offers and len(offers) > 0:
                result = "## 🎁 العروض الحالية\n\n"
                offers_to_show = offers[:5] if isinstance(offers, list) else []
                
                for offer in offers_to_show:
                    title = offer.get('title', offer.get('name', 'عرض بدون عنوان'))
                    desc = offer.get('description', '')[:100]
                    end_date = offer.get('end_date', 'غير محدد')
                    
                    result += f"### {title}\n"
                    if desc:
                        result += f"{desc}\n"
                    result += f"📅 ينتهي في: {end_date}\n"
                    result += "---\n"
                return result
            else:
                return "🎯 لا توجد عروض حالياً"
        else:
            return "⚠️ تعذر جلب العروض حالياً. الرجاء المحاولة لاحقاً."
            
    except Exception:
        return "⚡ حدث خطأ في جلب العروض. الرجاء المحاولة مرة أخرى."

def get_categories():
    """الحصول على الفئات"""
    try:
        categories_url = f"{API_URL.rstrip('/')}/categories"
        response = requests.get(categories_url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            if isinstance(data, list):
                categories = data
            elif isinstance(data, dict) and 'data' in data:
                categories = data['data'] if isinstance(data['data'], list) else [data['data']]
            else:
                categories = []
            
            if categories and len(categories) > 0:
                result = "## 📁 فئات المنتجات\n\n"
                for category in categories[:10]:
                    name = category.get('name', 'فئة بدون اسم')
                    result += f"• **{name}**\n"
                return result
            else:
                return "📂 لا توجد فئات متاحة"
        else:
            return "⚠️ تعذر جلب الفئات حالياً. الرجاء المحاولة لاحقاً."
            
    except Exception:
        return "⚡ حدث خطأ في جلب الفئات. الرجاء المحاولة مرة أخرى."

def chat_response(message, history):
    """رد البوت الذكي - مبسط للعملاء"""
    msg_clean = message.strip().lower()
    
    # قاموس الأوامر مع الدوال المناسبة
    commands = {
        "خدمات": get_services,
        "الخدمات": get_services,
        "services": get_services,
        "عروض": get_offers,
        "العروض": get_offers,
        "offers": get_offers,
        "فئات": get_categories,
        "categories": get_categories,
        "مساعدة": lambda: get_help(),
        "مساعده": lambda: get_help(),
        "help": lambda: get_help(),
        "مرحبا": lambda: get_welcome(),
        "اهلا": lambda: get_welcome(),
        "hello": lambda: get_welcome(),
        "السلام عليكم": lambda: get_welcome(),
        "وعليكم السلام": lambda: get_welcome(),
        "شكرا": "🌟 العفو! يسعدني أن أكون في خدمتك. هل يمكنني مساعدتك بأي شيء آخر؟",
        "thank you": "🌟 You're welcome! Is there anything else I can help with?",
        "اتصل بنا": "📞 للتواصل مع خدمة العملاء:\nواتساب: https://wa.me/966541768792",
        "تواصل": "📞 للتواصل مع خدمة العملاء:\nواتساب: https://wa.me/01100248094",
        "whatsapp": "📞 تواصل عبر واتساب:\nhttps://wa.me/966541768792",
        "المتجر": "🏪 **متجر الأهرام**\n\n🔗 زورونا على:\n• الموقع الإلكتروني: https://alahrm.com\n\n📞 للاستفسارات:\n• واتساب: https://wa.me/966541768792",
        "عن المتجر": "🏪 **عن متجر الأهرام**\n\nمتجر إلكتروني متكامل يقدم:\n🛍️ منتجات متنوعة عالية الجودة\n🔧 خدمات ما بعد البيع\n🚚 توصيل سريع\n💰 أسعار تنافسية\n\n🌐 الموقع: https://alahrm.com",
    }
    
    # التحقق من الأوامر المباشرة
    for cmd, response in commands.items():
        if cmd == msg_clean or cmd in msg_clean:
            if callable(response):
                return response()
            else:
                return response
    
    if not msg_clean:
        return "👋 مرحباً! كيف يمكنني مساعدتك اليوم؟ جرب كتابة 'مساعدة' للتعرف على ما يمكنني فعله."
    
    # إذا لم يكن الأمر معروفاً، نفترض أنه بحث عن منتج
    return search_products(message)

def get_help():
    """رسالة المساعدة - مبسطة للعملاء"""
    return """
## 📚 **كيف يمكنني مساعدتك؟**

أنا مساعدك الذكي في متجر الأهرام. يمكنني:

### 🔍 **البحث عن المنتجات**:
اكتب اسم المنتج الذي تبحث عنه
مثال: `مركز الوان US` أو `ألوان`

### 📂 **تصفح الفئات**:
اكتب `فئات` لعرض فئات المنتجات المتاحة

### 🔧 **الخدمات المتاحة**:
اكتب `خدمات` للتعرف على خدماتنا

### 🎁 **العروض والتخفيضات**:
اكتب `عروض` لرؤية العروض الحالية

### 💬 **معلومات أخرى**:
- `مرحبا` للترحيب
- `مساعدة` لعرض هذه التعليمات
- `اتصل بنا` لمعلومات التواصل
- `المتجر` لزيارة موقعنا

### 📞 **للتواصل المباشر**:
واتساب: https://wa.me/966541768792
"""

def get_welcome():
    """رسالة الترحيب - ودية للعملاء"""
    return """
## 🤖 **مرحباً بك في متجر الأهرام!** 👋

يسعدني أن أكون مساعدك اليوم. أنا هنا لمساعدتك في:

🔍 **البحث عن المنتجات والأسعار**  
📂 **استعراض الفئات والتصنيفات**  
🔧 **التعرف على الخدمات المتاحة**  
🎁 **معرفة العروض والتخفيضات الحالية**

### 🚀 **لنبدأ! جرب أحد هذه الخيارات:**
- اكتب **اسم منتج** للبحث عنه (مثل: `مركز الوان US`)
- اكتب **`فئات`** لرؤية تصنيفات المنتجات
- اكتب **`خدمات`** للتعرف على خدماتنا
- اكتب **`عروض`** للاطلاع على العروض الحالية
- اكتب **`مساعدة`** لمعرفة المزيد عن كيفية استخدامي

### 🔗 **روابط مفيدة:**
- موقع المتجر: https://alahrm.com
- للاستفسارات عبر واتساب: https://wa.me/966541768792

🌟 **كيف يمكنني خدمتك اليوم؟**
"""

# ============= واجهة المستخدم النظيفة =============

def respond(message, chat_history):
    """دالة معالجة الرسائل للعملاء"""
    if chat_history is None:
        chat_history = []
    
    # إضافة رسالة المستخدم
    chat_history.append({"role": "user", "content": message})
    
    # الحصول على رد البوت
    bot_message = chat_response(message, chat_history)
    
    # إضافة رد البوت
    chat_history.append({"role": "assistant", "content": bot_message})
    
    return "", chat_history

# بناء واجهة المستخدم النظيفة
with gr.Blocks(title="مساعد متجر الأهرام") as demo:
    # العنوان الرئيسي
    gr.Markdown("""
    # 🤖 مساعد متجر الأهرام
    ### مرحباً! أنا هنا لمساعدتك في العثور على ما تبحث عنه
    """)
    
    # قسم الدردشة
    chatbot = gr.Chatbot(
        label="💬 محادثة مع المساعد",
        height=500
    )
    
    msg = gr.Textbox(
        label="اكتب رسالتك هنا",
        placeholder="مثال: مركز الوان US، خدمات، عروض، فئات، مساعدة...",
        scale=4
    )
    
    clear = gr.Button("🗑️ مسح المحادثة", variant="secondary")
    
    # ربط إرسال الرسالة
    msg.submit(respond, [msg, chatbot], [msg, chatbot])
    
    # زر مسح المحادثة
    def clear_chat():
        return []
    
    clear.click(clear_chat, None, chatbot, queue=False)
    
    # أمثلة سريعة للاستخدام
    gr.Examples(
        examples=[
            ["مركز الوان US"],
            ["فئات"],
            ["خدمات"],
            ["عروض"],
            ["اتصل بنا"],
            ["مساعدة"],
            ["مرحبا"]
        ],
        inputs=msg,
        label="💡 جرب أحد هذه الأمثلة للبدء"
    )
    
    # معلومات مفيدة في الأسفل
    gr.Markdown("---")
    gr.Markdown("""
    ### 🌟 **كيف يمكنني مساعدتك؟**
    
    يمكنني البحث عن المنتجات وعرض الخدمات والعروض والفئات. 
    فقط اكتب ما تبحث عنه وسأحاول مساعدتك!
    
    ### 📞 **للتواصل مع خدمة العملاء:**
    📱 **الواتساب:**\n• [https://wa.me/966541768792](https://wa.me/966541768792)\n• [https://wa.me/01100248094](https://wa.me/01100248094)
    
    ### 🌐 **زيارة موقعنا:**
    [https://alahrm.com](https://alahrm.com)
    """)

# تشغيل التطبيق
if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft())