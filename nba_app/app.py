import streamlit as st
from data_provider import NBABackend

# Inicjalizacja backendu
backend = NBABackend()

st.set_page_config(page_title="NBA Prop Tracker", layout="wide")
st.title("🏀 NBA Stats vs Betting Odds")

# Sidebar - Wybór zawodnika
player = st.sidebar.selectbox("Wybierz zawodnika:", ["Jeremy Sochan", "Luka Doncic"])

if player:
    stats = backend.get_player_stats(player)
    odds = backend.get_betting_odds(player)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Średnia punktów (ESPN)", stats['points_avg'])
    
    with col2:
        st.metric("Linia bukmachera", odds['line'], delta=round(stats['points_avg'] - odds['line'], 2))
    
    with col3:
        st.write("**Kursy:**")
        st.button(f"Over {odds['line']}: {odds['over_odds']}")
        st.button(f"Under {odds['line']}: {odds['under_odds']}")

    # Prosta analiza logiczna
    if stats['points_avg'] > odds['line']:
        st.success(f"Analiza: Średnia {player} jest wyższa niż linia buka! Warto rozważyć 'Over'.")