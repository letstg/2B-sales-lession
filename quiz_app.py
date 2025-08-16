# quiz_app.py - Final Version with User Styles
import streamlit as st
import random

# =========================================================
# 题库：第一课的热身测试题。
# =========================================================
raw_question_bank = {
    "第一课：课前热身": [
        {
            "id": 101,
            "question": "您认为工业品销售成功的关键是什么？",
            "options": {
                "A": "能说会道，和客户关系好",
                "B": "对产品技术参数了如指掌",
                "C": "深入理解客户的业务和痛点",
                "D": "能提供市场最低价"
            },
            "correct_answer": "C"
        },
        {
            "id": 102,
            "question": "工业品销售的决策过程通常是理性的，很少受感性因素影响。",
            "options": {
                "A": "正确",
                "B": "错误"
            },
            "correct_answer": "A"
        }
    ]
}

# 在初始化题库时，自动为每个题目添加 'skill' 键
full_question_bank = {
    skill: [dict(q, skill=skill) for q in questions]
    for skill, questions in raw_question_bank.items()
}

# =========================================================
# 初始化 Streamlit 的会话状态
# =========================================================
if 'quiz_state' not in st.session_state:
    st.session_state.quiz_state = {
        'skill_stats': {skill: {'correct': 0, 'total': 0} for skill in full_question_bank.keys()},
        'asked_question_ids': set(),
        'current_question_obj': None,
        'finished': False
    }

# =========================================================
# 逻辑：获取下一道题 (按顺序出题)
# =========================================================
def get_next_question():
    state = st.session_state.quiz_state
    all_questions = [q for questions in full_question_bank.values() for q in questions]
    unasked_questions = [q for q in all_questions if q['id'] not in state['asked_question_ids']]
    return unasked_questions[0] if unasked_questions else None

# =========================================================
# 处理用户提交答案的逻辑
# =========================================================
def handle_submit(selected_option):
    state = st.session_state.quiz_state
    current_question_obj = state['current_question_obj']
    
    if current_question_obj:
        skill = current_question_obj["skill"]
        is_correct = (selected_option == current_question_obj["correct_answer"])
        
        state['skill_stats'][skill]['total'] += 1
        if is_correct:
            state['skill_stats'][skill]['correct'] += 1
        
        if is_correct:
            st.toast("回答正确！✅", icon="🎉")
        else:
            st.toast(f"再想想哦！正确答案是 {current_question_obj['correct_answer']}", icon="🤔")

    next_question = get_next_question()
    
    if next_question:
        state['current_question_obj'] = next_question
        state['asked_question_ids'].add(next_question['id'])
    else:
        state['finished'] = True
        state['current_question_obj'] = None

# =========================================================
# 网页界面主体
# =========================================================
st.title("TO B 销售实战微课 - 课前热身")
st.markdown("---")

state = st.session_state.quiz_state

# 1. 初始化：如果测试未开始，则获取第一道题
if not state['finished'] and state['current_question_obj'] is None:
    first_question = get_next_question()
    if first_question:
        state['current_question_obj'] = first_question
        state['asked_question_ids'].add(first_question['id'])
    else:
        state['finished'] = True
    st.rerun()

# 2. 如果测试未结束，显示题目和选项
if not state['finished'] and state['current_question_obj']:
    current_question = state['current_question_obj']
    num_tested = len(state['asked_question_ids'])
    total_possible = sum(len(q_list) for q_list in full_question_bank.values())
    
    st.progress((num_tested - 1) / total_possible, text=f"进度：{num_tested} / {total_possible}")
    st.subheader(f"问题 {num_tested}:")
    st.markdown(f"**{current_question['question']}**")
    
    with st.form(key=f"quiz_form_{current_question['id']}"):
        selected_option = st.radio(
            "请选择您的答案：",
            options=list(current_question["options"].keys()),
            format_func=lambda x: f"{x}. {current_question['options'][x]}",
            key=f"radio_{current_question['id']}"
        )
        submit_button = st.form_submit_button("提交答案")

    if submit_button:
        handle_submit(selected_option)
        st.rerun()

# 3. 测试结束后，显示结果和自定义按钮
elif state['finished']:
    st.balloons()
    st.success("🎉 您已完成热身测试！")
    st.write("---")
    st.subheader("测试结果")
    
    stats = state['skill_stats']["第一课：课前热身"]
    correct_rate = (stats['correct'] / stats['total'] * 100) if stats['total'] > 0 else 0
    st.write(f"**您的得分：{correct_rate:.0f} 分** (答对 {stats['correct']} / 总计 {stats['total']} 题)")
    st.progress(correct_rate / 100)

    # --- 自定义按钮部分 (已更新) ---
    st.markdown("""
    <style>
    a:link , a:visited{
    color: #FFFFFF; /* 文字颜色：白色 */
    background-color: #d0a933; /* 按钮背景色：已更新 */
    padding: 12px 25px;
    text-align: center;
    text-decoration: none;
    display: inline-block;
    border-radius: 8px;
    border: none;
    font-size: 16px;
    font-weight: bold;
    cursor: pointer;
    transition: background-color 0.3s;
    margin-top: 20px; /* 增加一点顶部间距 */
    }
    a:hover, a:active {
    background-color: #b8952d; /* 鼠标悬停时的深色版本 */
    color: #FFFFFF;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        '<a href="https://www.canva.com/design/DAGwN4vnOHw/BdG-ldMGPRUQ5rs420LmTQ/watch?utm_content=DAGwN4vnOHw&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h072c5242ab" target="_self">返回课程，开始学习！</a>',
        unsafe_allow_html=True
    )
