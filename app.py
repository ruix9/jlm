import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="讲李貌观察记录 · 云溯限定版", page_icon="🌙", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@500;700&family=Noto+Sans+SC:wght@400;500;700&display=swap');
:root{
  --bg:#fff7f4; --card:#ffffffcc; --ink:#3c2c2a; --muted:#7f6862; --accent:#d88984; --accent2:#f3c7bd; --line:#f2d9d3;
}
html, body, [class*="css"] {font-family:'Noto Sans SC', sans-serif; color:var(--ink);} 
.stApp {background: radial-gradient(circle at 10% 0%, #ffe9e2 0, transparent 33%), linear-gradient(180deg,#fff7f4 0%,#fffdfb 52%,#fff7f4 100%);} 
.block-container {padding-top:2.5rem; padding-bottom:4rem; max-width:1180px;}
.hero {padding:54px 36px; border-radius:32px; background:linear-gradient(135deg,#fff 0%,#fff0eb 100%); border:1px solid var(--line); box-shadow:0 20px 60px rgba(216,137,132,.18); text-align:center; margin-bottom:28px;}
.hero h1 {font-family:'Noto Serif SC',serif; font-size:54px; margin:0; letter-spacing:.04em; color:#3c2c2a;}
.hero p {font-size:19px; color:var(--muted); margin:14px auto 0; max-width:760px; line-height:1.9;}
.badge {display:inline-block; padding:8px 14px; border-radius:999px; background:#fff8f5; border:1px solid #f0d5ce; color:#a76662; font-weight:700; margin-bottom:18px;}
.card {background:var(--card); border:1px solid var(--line); border-radius:26px; padding:26px; box-shadow:0 14px 34px rgba(98,58,48,.08); margin:14px 0;}
.card h2 {font-family:'Noto Serif SC',serif; margin:0 0 14px; font-size:28px;}
.soft {color:var(--muted); line-height:1.9; font-size:16px;}
.metric-card {background:#fff; border:1px solid var(--line); border-radius:22px; padding:20px; text-align:center; box-shadow:0 10px 22px rgba(98,58,48,.06);}
.metric-card .num {font-size:38px; font-weight:800; color:#b96c68;}
.metric-card .label {color:var(--muted); font-size:14px; margin-top:4px;}
.quote {font-family:'Noto Serif SC',serif; background:#fff5f1; border-left:5px solid #d88984; padding:18px 22px; border-radius:18px; line-height:2; color:#573b37;}
.timeline-item {padding:16px 18px; border-radius:18px; background:#fff; border:1px solid var(--line); margin-bottom:10px;}
.timeline-item b {color:#b96c68;}
.raw {white-space:pre-wrap; line-height:1.85; font-size:15px; background:#fff; border:1px solid var(--line); border-radius:24px; padding:24px; color:#4a3935;}
.small-note {font-size:13px; color:#947771;}
hr {border:none; border-top:1px solid #f1d8d2; margin:28px 0;}
</style>
""", unsafe_allow_html=True)

meetings = pd.DataFrame([
    ["第1次", "1.16", "上海", 9, 1, 8],
    ["第2次", "1.17", "杭州", 10, 4.5, 5.5],
    ["第3次", "1.24", "杭州", 3, 3, 0],
    ["第4次", "1.25", "无锡", 9, 5, 4],
    ["第5次", "1.31", "上海", 9, 6, 3],
    ["第6次", "2.28", "杭州", 12, 5, 7],
    ["第7次", "3.14", "杭州", 15, 3.5, 11.5],
    ["第8次", "4.4", "杭州", 15, 3, 12],
    ["第9次", "4.12", "昆山", 3, 1.5, 1.5],
    ["第10次", "4.18", "上海", 13, 5, 8],
    ["第11次", "4.24", "杭州", 6, 1, 5],
    ["第12次", "4.25", "上海", 12, 7, 5],
    ["第13次", "4.26", "上海", 12, 3, 9],
], columns=["见面", "日期", "城市", "总时长", "拍照", "聊天"])
meetings["标签"] = meetings["日期"] + " " + meetings["城市"]

interactions = pd.DataFrame([
    ["贴脸拍",10,"拍照"],["捧脸拍",10,"拍照"],["眼睛比心",4,"拍照"],["收下巴",4,"拍照"],
    ["夸团子",3,"关于团子"],["夸你帅",10,"由于情不自禁沉浸在你的美貌里"],["夸你好小的脸",8,"由于情不自禁沉浸在你的美貌里"],
    ["你太热需要握手分担热量凉快些",8,"奇怪但合理的默契"],["讲李貌哥哥好man啊",2,"一些被迫夸讲"],["讲李貌哥哥好聪明",1,"一些被迫夸讲"],
    ["看手相",5,"中医和玄学"],["讨论八字和因果",2,"中医和玄学"],["推荐艾灸",2,"中医和玄学"],["把脉",1,"中医和玄学"],
    ["聊你的工作",2,"关于工作"],["聊我的工作",2,"关于工作"],["你夸我身高",2,"夸我的"],["你夸我性格好",1,"夸我的"],
    ["和你超有氛围感",2,"我夸你的"],["手黑手白争论",5,"争论"],["你说我笨蛋",1,"争论"],
    ["沫宸",9,"一些其他人的存在感"],["我主动提其他嘉宾",4,"一些其他人的存在感"]
], columns=["话题", "次数", "分类"])

raw_text = """讲李貌

一切的开始：你去年的一次直播让我印象深刻，你说转行的时候一个月投了一千多份简历，这实在是激励到那时的我了，这比828的帅气鹦鹉哥更让我记忆深刻和触动。


拍照：
贴脸拍*10
捧脸拍*10
眼睛比心*4
收下巴*4

夸团子*3

由于情不自禁沉浸在你的美貌里：
夸你帅*10
夸你好小的脸*8

你太热需要握手分担热量凉快些*8

一些被迫夸讲：
讲李貌哥哥好man啊*2
讲李貌哥哥好聪明*1

中医和玄学：
看手相*5
讨论八字和因果*2
推荐艾灸*2（虽然至今还未开始）
把脉*1
收获：手腕旧伤教我拨手臂的一根筋*1，瘦腰的按摩手法*1

关于工作：
聊你的工作*2
聊我的工作*2


夸我的：
身高*2
性格好*1

我夸你的：
和你超有氛围感*2


争论：
我们俩的手黑手白争论*5（包括被污蔑用素颜霜1次啊，我没有用啊！）
你说我笨蛋*1


一些其他人的存在感：
沫宸*9（其中你说他帅*2，为他开脱记不住我名字*1，父与子*3）
我主动提其他嘉宾*4（为了告诉你你是我最喜欢的所以自信一点吧*3，玩外号游戏*1）

我的id：
4.4和4.12告诉你我叫云溯
4.18我说云你接出了溯
4.24号你基本记得了云溯
4.25号直接说出全名
4.26号甚至偷偷给沫宸补课，且竟然记住了我的三个ID：我一直跟你说的云溯，朋友喊我的微信id柠檬，以及连朋友都没记住的抖音id铃兰与月。
5.1号朋友帮我CP远集，你很笃定记得我有包括云溯、柠檬在内的三个id。


达成浪漫过敏成就：
4.4连续拒绝你三次：拒绝你的“把自己送你”，拒绝花代表你的心意，拒绝贴贴脸，这些竟然都在开场一分钟内发生。


第一次见面：1.16上海，9分钟
1. 拍照时长1min，聊天8min

第二次见面：1.17杭州，10分钟
1. 拍照时长4.5min，聊天5.5min

第三次见面：1.24杭州，3分钟
1. 拍照时长3min，聊天0min。

第四次见面：1.25无锡，9分钟
1. 拍照时长5min，聊天4min

第五次见面：1.31上海，9分钟
1. 拍照时长6min，聊天3min

第六次见面：2.28杭州，12分钟
1. 拍照时长5min，聊天7min

第七次见面，3.14杭州，15分钟
1. 拍照时长3.5min，聊天11.5min

第八次见面，4.4杭州，15分钟
1. 拍照时长3min，聊天12min

第九次见面，4.12昆山，3分钟
1. 拍照时长1.5min，聊天1.5min

第十次见面，4.18上海，13分钟
1. 拍照时长5min，聊天时长8min

第十一次见面，4.24杭州，6分钟
1. 拍照时长1min，聊天时长5min

第十二次见面，4.25上海，12分钟
1. 拍照时长7min，聊天时长5min

第十三次见面，4.26上海，12分钟
1. 拍照时长3min，聊天时长9min


2026.1.16～2026.4.26总计见面176分钟，在128分钟只有我和你的时间里，我们拍照48.5min，聊天79.5min。"""

st.markdown("""
<div class="hero">
  <div class="badge">云溯限定版 · 只给讲李貌看的互动报告</div>
  <h1>讲李貌观察记录</h1>
  <p>不是统计，是我记住你的方式。<br>从一次直播开始，到十三次线下见面；从“我叫云溯”，到你笃定记得我有三个 ID。</p>
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
for col, num, label in zip([col1,col2,col3,col4], ["13次", "176min", "128min", "79.5min"], ["线下见面", "总计见面", "只有我和你的时间", "聊天时长"]):
    col.markdown(f"<div class='metric-card'><div class='num'>{num}</div><div class='label'>{label}</div></div>", unsafe_allow_html=True)

st.markdown("<div class='card'><h2>一切的开始</h2><div class='quote'>你去年的一次直播让我印象深刻，你说转行的时候一个月投了一千多份简历，这实在是激励到那时的我了，这比828的帅气鹦鹉哥更让我记忆深刻和触动。</div><p class='soft'>所以这份整理不是从拍照开始的，是从“那时候的我真的被你鼓励到”开始的。</p></div>", unsafe_allow_html=True)

st.markdown("<div class='card'><h2>见面时间线：从 1.16 到 4.26</h2><p class='soft'>有些见面很短，有些聊天很长；但它们连起来，好像就变成了一条只有我们知道的进度条。</p></div>", unsafe_allow_html=True)
fig = go.Figure()
fig.add_trace(go.Bar(name='拍照', x=meetings['标签'], y=meetings['拍照']))
fig.add_trace(go.Bar(name='聊天', x=meetings['标签'], y=meetings['聊天']))
fig.update_layout(barmode='stack', height=430, margin=dict(l=20,r=20,t=40,b=40), yaxis_title='分钟', xaxis_title='', legend_title='', plot_bgcolor='rgba(255,255,255,0)', paper_bgcolor='rgba(255,255,255,0)')
st.plotly_chart(fig, use_container_width=True)

left, right = st.columns([1.1, .9])
with left:
    st.markdown("<div class='card'><h2>我们把 128 分钟用在了哪里</h2><p class='soft'>拍照 48.5 分钟，聊天 79.5 分钟。看起来是来拍照的，结果更多时间都在聊天。</p></div>", unsafe_allow_html=True)
    pie = px.pie(names=['拍照','聊天'], values=[48.5,79.5], hole=.55)
    pie.update_layout(height=360, margin=dict(l=20,r=20,t=20,b=20), paper_bgcolor='rgba(255,255,255,0)')
    st.plotly_chart(pie, use_container_width=True)
with right:
    st.markdown("<div class='card'><h2>高频互动排行榜</h2><p class='soft'>如果次数能说明一点点什么，那最明显的是：贴脸、捧脸、夸你帅，以及不知为何总在给你降温。</p></div>", unsafe_allow_html=True)
    top = interactions.sort_values('次数', ascending=True).tail(10)
    bar = px.bar(top, x='次数', y='话题', orientation='h', text='次数')
    bar.update_layout(height=420, margin=dict(l=20,r=20,t=20,b=20), xaxis_title='次数', yaxis_title='', paper_bgcolor='rgba(255,255,255,0)', plot_bgcolor='rgba(255,255,255,0)')
    st.plotly_chart(bar, use_container_width=True)

st.markdown("<div class='card'><h2>ID 记忆进度条</h2><p class='soft'>这部分建议你认真看，因为这是整份报告里我最得意的一条线：从我告诉你，到你接出来，再到你替别人补课。</p></div>", unsafe_allow_html=True)
steps = [
    ("4.4 & 4.12", "告诉你我叫云溯"),
    ("4.18", "我说云，你接出了溯"),
    ("4.24", "你基本记得了云溯"),
    ("4.25", "直接说出全名"),
    ("4.26", "偷偷给沫宸补课，并记住云溯、柠檬、铃兰与月"),
    ("5.1", "朋友帮我 CP 远集，你笃定记得我有包括云溯、柠檬在内的三个 ID"),
]
for date, text in steps:
    st.markdown(f"<div class='timeline-item'><b>{date}</b> · {text}</div>", unsafe_allow_html=True)

colA, colB = st.columns(2)
with colA:
    st.markdown("""
    <div class="card">
      <h2>达成浪漫过敏成就</h2>
      <p class="soft">4.4 连续拒绝你三次：拒绝你的“把自己送你”，拒绝花代表你的心意，拒绝贴贴脸，而且都发生在开场一分钟内。</p>
      <div class="quote">结论：不是不浪漫，是反应太快，来不及承认。</div>
    </div>
    """, unsafe_allow_html=True)
with colB:
    st.markdown("""
    <div class="card">
      <h2>奇怪但合理的默契</h2>
      <p class="soft">我们俩的手黑手白争论 *5，你说我笨蛋 *1；你太热需要握手分担热量凉快些 *8。</p>
      <div class="quote">有些互动很难归类，所以只能暂时命名为：讲李貌限定版默契。</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div class='card'><h2>原始记录全文</h2><p class='soft'>以下为原样保留的整理内容，没有删减；前面的图表和小标题，只是把它换成了更适合给你看的样子。</p></div>", unsafe_allow_html=True)
st.markdown(f"<div class='raw'>{raw_text}</div>", unsafe_allow_html=True)

st.markdown("""
<div class="hero" style="margin-top:34px; padding:42px 34px;">
  <div class="badge">最后一页</div>
  <h1 style="font-size:38px;">所以，讲李貌</h1>
  <p>如果你之后真的暂时不接活动了，那这份记录就先替我留下来。<br>它不是为了证明什么，只是想让你知道：你被我认真记住过，也希望你再多记住我一点。</p>
</div>
""", unsafe_allow_html=True)
