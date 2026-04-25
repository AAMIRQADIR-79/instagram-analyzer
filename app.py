import json
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Instagram Analyzer", layout="centered")

st.title("📊 Instagram Followers Analyzer")

followers_file = st.file_uploader("Upload followers_1.json", type="json")
following_file = st.file_uploader("Upload following.json", type="json")

# ---------- FUNCTIONS ----------

def extract_usernames_followers(data):
    usernames = set()

    for user in data:
        try:
            value = user["string_list_data"][0].get("value")
            if value:
                usernames.add(value)
        except:
            continue

    return usernames


def extract_usernames_following(data):
    usernames = set()

    following_list = data.get("relationships_following", [])

    for user in following_list:
        try:
            # 🔥 FIX: use "title" instead of "value"
            username = user.get("title")
            if username:
                usernames.add(username)
        except:
            continue

    return usernames


# ---------- MAIN ----------

if followers_file and following_file:
    followers_data = json.load(followers_file)
    following_data = json.load(following_file)

    followers = extract_usernames_followers(followers_data)
    following = extract_usernames_following(following_data)

    st.write("Followers count:", len(followers))
    st.write("Following count:", len(following))

    not_following_back = following - followers
    not_followed_back = followers - following
    mutuals = followers & following

    st.success("Analysis Complete ✅")

    st.subheader(f"❌ People who DON'T follow you back ({len(not_following_back)})")
    st.write(sorted(not_following_back))

    st.subheader(f"👻 People who follow you but you DON'T follow ({len(not_followed_back)})")
    st.write(sorted(not_followed_back))

    st.subheader(f"🤝 Mutual Followers ({len(mutuals)})")
    st.write(sorted(mutuals))

    # CSV fix
    df = pd.DataFrame({
        "Not Following Back": pd.Series(list(not_following_back)),
        "You Don't Follow Back": pd.Series(list(not_followed_back)),
        "Mutuals": pd.Series(list(mutuals))
    })

    csv = df.to_csv(index=False)

    st.download_button(
        label="📥 Download Results",
        data=csv,
        file_name="instagram_analysis.csv",
        mime="text/csv"
    )