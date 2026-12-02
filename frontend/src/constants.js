// 카테고리별 아이콘과 색 (이미지가 없을 때 카드·마커에 사용)
export const CATEGORY_STYLE = {
  nature: { emoji: '🌲', color: '#3f8f5a' },
  culture: { emoji: '🏛️', color: '#8a5a3c' },
  food: { emoji: '🍜', color: '#d0563b' },
  activity: { emoji: '🎢', color: '#2f74c0' },
  cafe: { emoji: '☕', color: '#9b6a3f' },
  photo: { emoji: '📷', color: '#a04fb0' },
}

export const SORTS = [
  { code: 'recommend', name: '추천순' },
  { code: 'distance', name: '거리순' },
  { code: 'popular', name: '인기순' },
]

export const DEFAULT_REGION = 'ganhyeon'
