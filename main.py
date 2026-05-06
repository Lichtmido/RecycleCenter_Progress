import streamlit as st
from fractions import Fraction

# ページの設定
st.set_page_config(page_title="積荷進捗管理アプリ", layout="centered")

def render_progress_page(label, goal_weight, key_suffix, is_custom=False):
    """各ページの進捗表示UIをレンダリングする共通関数"""
    st.subheader(f"目標: {label}")
    
    # カスタムページの場合は目標重量を入力可能にする
    if is_custom:
        goal_weight = st.number_input(
            "目標重量を設定してください (kg)",
            min_value=0.001,
            value=goal_weight,
            step=1.0,
            format="%.3f",
            key=f"goal_{key_suffix}"
        )
    
    st.write(f"目標重量: **{goal_weight:,.3f} kg**")
    
    # 1. 重量入力機能 (小数点第三位まで)
    current_weight = st.number_input(
        "現在の積荷重量を入力してください (kg)",
        min_value=0.000,
        max_value=max(current_weight if 'current_weight' in locals() else 0, goal_weight * 10.0), # 柔軟な入力を許容
        value=0.000,
        step=0.001,
        format="%.3f",
        key=f"input_{key_suffix}"
    )

    st.divider()

    # 2. 進捗計算
    progress_rate = min(current_weight / goal_weight, 1.0) # バーが1.0を超えないよう制限
    percentage = (current_weight / goal_weight) * 100

    # 分数表示の計算
    if current_weight > 0:
        display_fraction = Fraction(str(current_weight)) / Fraction(str(goal_weight))
        fraction_text = f"{display_fraction.numerator} / {display_fraction.denominator}"
    else:
        fraction_text = "0 / 1"

    # 3. 表示機能
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(label="進捗率 (%)", value=f"{percentage:.3f} %")
    
    with col2:
        st.metric(label="進捗状況 (分数)", value=fraction_text)

    # 進捗バー
    st.progress(progress_rate)

    # 補助情報
    remaining = goal_weight - current_weight
    if remaining > 0:
        st.info(f"目標達成まであと **{remaining:.3f} kg** です。")
    else:
        st.success(f"目標重量に到達しました！ (超過: {abs(remaining):.3f} kg)")

def main():
    st.title("📦 積荷進捗管理システム")
    
    # タブの作成（600kg, 1500kg, 4000kg, カスタム）
    tab1, tab2, tab3, tab4 = st.tabs(["600kg", "1500kg", "4000kg", "カスタム"])

    with tab1:
        render_progress_page("600kg", 600.0, "600")

    with tab2:
        render_progress_page("1500kg", 1500.0, "1500")

    with tab3:
        render_progress_page("4000kg", 4000.0, "4000")

    with tab4:
        render_progress_page("カスタム設定", 5500.0, "custom", is_custom=True)

if __name__ == "__main__":
    main()