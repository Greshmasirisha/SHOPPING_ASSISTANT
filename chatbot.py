def chatbot_response(user_msg):
    user_msg = user_msg.lower()

    if "hi" in user_msg or "hello" in user_msg:
        return "Hello! 😊 What do you want? Dresses, shoes, or mobiles?"

    elif "dress" in user_msg:
        return "👗 Casual Dress, Party Wear, Long Gown"

    elif "shoes" in user_msg:
        return "👟 Sneakers, 👠 Heels, 🩴 Flats"

    elif "mobile" in user_msg:
        return "📱 iPhone, Samsung, OnePlus"

    else:
        return "Sorry 😅 Try dress, shoes, or mobile"