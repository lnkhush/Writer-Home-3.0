import streamlit as st
import json
import os

st.set_page_config(page_title="文案灵感管理器", layout="wide")
st.title("文案灵感管理器")

SAVE_FILE = "ideas.json"

# 读取本地存储
def load_ideas():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# 保存灵感到文件
def save_ideas(data):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# 初始化
if "ideas" not in st.session_state:
    st.session_state.ideas = load_ideas()

# 新增灵感区域
with st.form("add_idea"):
    content = st.text_area("写下你的灵感句子：")
    tag = st.text_input("标签（多个标签使用英文逗号隔开）")
    submit = st.form_submit_button("保存灵感✨")
    if submit and content.strip():
        st.session_state.ideas.append({"text": content, "tag": tag})
        save_ideas(st.session_state.ideas)
        st.success("灵感已存入库！")

st.divider()

# 导入备份功能
uploaded_file = st.file_uploader("上传备份JSON文件，恢复灵感库", type=["json"])
if uploaded_file is not None:
    try:
        backup_data = json.load(uploaded_file)
        st.session_state.ideas = backup_data
        save_ideas(st.session_state.ideas)
        st.success("✅备份导入成功，灵感全部恢复！")
        st.rerun()
    except Exception:
        st.error("❌文件格式错误，请使用本程序导出的json备份")

st.divider()

# 搜索框
search_key = st.text_input("🔍按句子内容或者标签搜索灵感")
st.subheader("我的灵感库")

display_list = []
for item in st.session_state.ideas:
    if search_key.lower() in item["text"].lower() or search_key.lower() in item["tag"].lower():
        display_list.append(item)

if display_list:
    for index, item in enumerate(display_list):
        st.markdown(f"**{index + 1}.** {item['text']}")
        st.caption(f"标签：{item['tag']}")
        if st.button(f"🗑️删除 {index + 1}", key=f"del_{index}"):
            st.session_state.ideas.remove(item)
            save_ideas(st.session_state.ideas)
            st.rerun()
        st.divider()
else:
    st.info("暂无匹配灵感，来写下第一句吧")

# 导出备份
if st.session_state.ideas:
    json_output = json.dumps(st.session_state.ideas, ensure_ascii=False, indent=2)
    st.download_button("📥导出全部灵感备份（JSON）", data=json_output, file_name="my_inspiration_backup.json")
