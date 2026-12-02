// 카카오맵 SDK를 한 번만 로드한다. 키가 없거나 도메인이 등록 안 됐으면 reject
let loading = null

export function loadKakaoMap() {
  if (loading) return loading

  loading = new Promise((resolve, reject) => {
    const key = import.meta.env.VITE_KAKAO_KEY
    if (!key) return reject(new Error('VITE_KAKAO_KEY 가 .env 에 없어요'))

    const script = document.createElement('script')
    script.src = `https://dapi.kakao.com/v2/maps/sdk.js?appkey=${key}&autoload=false`
    script.onload = () => {
      if (!window.kakao?.maps) return reject(new Error('카카오맵 SDK 로드 실패'))
      window.kakao.maps.load(() => resolve(window.kakao))
    }
    script.onerror = () =>
      reject(new Error('카카오맵을 불러오지 못했어요. 키와 사이트 도메인 등록을 확인하세요'))
    document.head.appendChild(script)
  })
  return loading
}
