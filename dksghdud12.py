import streamlit as st
import folium
from streamlit_folium import st_folium

st.title("🌏 광영남자고등학교 지도 - 테스트용")

# 중심 좌표
center_lat, center_lon = 37.53758714716197, 126.82327111433354

# 슬라이더로 줌 레벨 조절
zoom_level = st.slider("지도 확대/축소 레벨(줌)", min_value=15, max_value=18, value=15)

# 마커 데이터
places = [
    {"name": "광영남자고등학교", "lat":  37.53758714716197, "lon": 126.82327111433354},
    {"name": "쥬씨", "lat": 37.53915112975985, "lon": 126.826817460039},
    {"name": "편의점", "lat": 37.53882553197326, "lon": 126.82597525975758}
]

# 기본 OpenStreetMap 지도 생성
m = folium.Map(location=[center_lat, center_lon], zoom_start=zoom_level)

# 마커 추가
for place in places:
    folium.Marker(
        location=[place['lat'], place['lon']],
        popup=place['name'],
        icon=folium.Icon(color='blue', icon='info-sign')
    ).add_to(m)

# 지도 Streamlit에 표시
st.subheader("지도 보기")
st_folium(m, width=700, height=500)
