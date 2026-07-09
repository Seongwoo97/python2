# 파이썬 지도 모듈 실습 [06_map_folium.py]

# [수행과제] 위 정보들을 지도에 표시하기
#1. 위 장소들의 위도, 경도 정보를 이용하여 마커 표시
#2. 마커의 툴팁에는 [상호명(장소명)]이 표시
#3. 마커의 팝업에는 [주소, 전화번호]가 표시
#4. 각 마커의 팝업을 클릭하면 장소들의 [상세정보페이지url]을 이용하여 새 탭으로 정보 보여주기
#5. 장소별 카테고리 구분에 따라 마커의 색상을 다르게 표시

# (지도 시각화 사례 조사)
# 구글 이미지 검색 : '데이터분석 지도 시각화'

import requests
import folium

url= 'https://dapi.kakao.com/v2/local/search/keyword.json'
headers= {'Authorization':'KakaoAK b5d5fdeb1d7414762bde10dd90e8753d'}

params= {'query':'맛집', 'x':'126.9296', 'y':'37.48422', 'radius':'20000', 'sort':'distance'}

response= requests.get(url, headers=headers, params=params)
# print(response.text)

response_dict= response.json()
items= response_dict['documents']

for item in items:
    print('장소명 : ', item['place_name'])
    print('주소 : ', item['road_address_name'])
    print('전화번호 : ', item['phone'])
    print('위도, 경도 : ', item['y'], ", ", item['x'])
    print('카테고리 : ', item['category_group_code'])
    print('상세정보페이지 url : ', item['place_url'])
    print('-'*40)
    print()

#-------------------------------------------------

center= [37.48422, 126.9296]

my_map= folium.Map(location=center, zoom_start=20, zoom_control=True)

html_content= f'<div>{'place_name'}'

for item in items:
        
        if item['category_group_code'] == 'FD6':
            icon= folium.Icon(color='red', icon_color='white', icon='tree-deciduous')
        else:
            icon= folium.Icon(color='green', icon_color='white', icon='glass')

        popup_content= f"""
        <div>
            <b>{item['place_name']}</b><br>
            주소 : {item['road_address_name']}<br>
            전화번호 : {item['phone']}<br>
            <a href="{item['place_url']}" target="_blank">지도에서 보기</a>
        </div>
        """

        iframe= folium.IFrame(popup_content, width=250, height=50)
        popup= folium.Popup(iframe, max_width=300)

        folium.Marker(
            location= [item['y'], item['x']],
            tooltip=  item['place_name'],
            popup= popup,
            icon= icon
        ).add_to(my_map)

my_map.show_in_browser()