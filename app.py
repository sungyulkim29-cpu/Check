import itertools
import threading

import streamlit as st

st.set_page_config(page_title="메뉴 주문대", page_icon="🍌", layout="wide")


@st.cache_resource
def get_store():
    """접속한 모든 기기가 함께 쓰는 저장소 (앱이 재시작되면 비워짐)"""
    return {"menus": [], "tickets": [], "ids": itertools.count(1), "lock": threading.Lock()}


store = get_store()
cart = st.session_state.setdefault("cart", {})  # 이 손님이 담은 메뉴: {메뉴: 개수}


def add_menu():
    name = st.session_state.new_menu.strip()
    with store["lock"]:
        if name and name not in store["menus"]:
            store["menus"].append(name)
    st.session_state.new_menu = ""


def delete_menu(menu):
    with store["lock"]:
        if menu in store["menus"]:
            store["menus"].remove(menu)
    cart.pop(menu, None)


def change(menu, step):
    cart[menu] = cart.get(menu, 0) + step
    if cart[menu] < 1:
        del cart[menu]


def submit():
    sid = st.session_state.sid.strip()
    name = st.session_state.name.strip()
    if not sid or not name:
        st.session_state.msg = ("warning", "학번과 이름을 먼저 적어 주세요.")
        return
    if not cart:
        st.session_state.msg = ("warning", "담은 메뉴가 없어요.")
        return
    with store["lock"]:
        store["tickets"].append({
            "id": next(store["ids"]),
            "sid": sid,
            "name": name,
            "items": [{"menu": m, "qty": q, "ready": 0} for m, q in cart.items()],
        })
    st.session_state.msg = ("success", f"{name}님 {sum(cart.values())}개 주문 완료")
    cart.clear()
    st.session_state.sid = ""
    st.session_state.name = ""


def check(ticket, item):
    with store["lock"]:
        item["ready"] = 0 if item["ready"] >= item["qty"] else item["ready"] + 1
    if item["ready"]:
        st.session_state.toast = f"{ticket['name']}님 {item['menu']} 1개 준비됐어요 ({item['ready']}/{item['qty']})"


def finish(ticket):
    with store["lock"]:
        if ticket in store["tickets"]:
            store["tickets"].remove(ticket)


@st.fragment(run_every=3)
def order_menu():
    if not store["menus"]:
        st.info("아직 메뉴가 없어요. '메뉴 관리'에서 먼저 적어 주세요.")
    cols = st.columns(2)
    for i, menu in enumerate(store["menus"]):
        with cols[i % 2].container(border=True):
            count = cart.get(menu, 0)
            label = f"{menu} · {count}개" if count else f"{menu} +1"
            st.button(label, key=f"plus_{menu}", on_click=change, args=(menu, 1),
                      type="primary" if count else "secondary", use_container_width=True)
            st.button("−1 빼기", key=f"minus_{menu}", on_click=change, args=(menu, -1),
                      disabled=not count, use_container_width=True)


@st.fragment(run_every=3)
def board():
    if "toast" in st.session_state:
        st.toast(st.session_state.pop("toast"))
    tickets = list(store["tickets"])
    n = len(tickets)
    if not n:
        st.info("들어온 주문이 없어요.")
        return
    per_row = 1 if n < 2 else 2 if n <= 4 else 3 if n <= 9 else 4
    size = 1.3 if n < 2 else 1.1 if n <= 4 else 0.9 if n <= 9 else 0.75
    st.markdown(f"<style>.st-key-board p {{font-size:{size}rem}}</style>", unsafe_allow_html=True)
    st.subheader(f"주문 현황 {n}건")
    with st.container(key="board"):
        for start in range(0, n, per_row):
            for col, t in zip(st.columns(per_row), tickets[start:start + per_row]):
                with col.container(border=True):
                    st.markdown(f"**{t['name']}** ({t['sid']})")
                    for i, item in enumerate(t["items"]):
                        done = item["ready"] >= item["qty"]
                        mark = "✅" if done else f"⬜ {item['ready']}/{item['qty']}"
                        st.button(f"{mark} {item['menu']} {item['qty']}개",
                                  key=f"chk_{t['id']}_{i}", on_click=check,
                                  args=(t, item), use_container_width=True)
                    st.button("완료", key=f"fin_{t['id']}", on_click=finish, args=(t,),
                              type="primary", use_container_width=True)


st.title("🍌 메뉴 주문대")
tab_order, tab_board, tab_menu = st.tabs(["주문하기", "주문 현황판", "메뉴 관리"])

with tab_order:
    c1, c2 = st.columns(2)
    c1.text_input("학번", key="sid")
    c2.text_input("이름", key="name")
    order_menu()
    st.button("주문 완료", on_click=submit, type="primary", use_container_width=True)
    if "msg" in st.session_state:
        kind, text = st.session_state.pop("msg")
        getattr(st, kind)(text)

with tab_board:
    board()

with tab_menu:
    st.text_input("메뉴 이름", key="new_menu", placeholder="예: 바나나우유")
    st.button("메뉴 추가", on_click=add_menu)
    for menu in store["menus"]:
        left, right = st.columns([4, 1])
        left.write(menu)
        right.button("삭제", key=f"del_{menu}", on_click=delete_menu, args=(menu,))
