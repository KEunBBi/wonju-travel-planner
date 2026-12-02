import { forwardRef } from 'react'
import { CATEGORY_STYLE } from './constants'

const PlaceCard = forwardRef(function PlaceCard({ place, rank, categoryName, active, onClick }, ref) {
  const style = CATEGORY_STYLE[place.category]

  return (
    <li ref={ref} className={`card${active ? ' active' : ''}`} onClick={onClick}>
      <div className="thumb" style={{ '--c': style.color }}>
        {place.imageUrl ? <img src={place.imageUrl} alt="" /> : <span>{style.emoji}</span>}
        <em>{rank}</em>
      </div>
      <div className="info">
        <div className="title">
          <h3>{place.name}</h3>
          <span className="tag" style={{ '--c': style.color }}>{categoryName}</span>
        </div>
        <p className="meta">
          <span className="star">★ {place.rating.toFixed(1)}</span>
          <span className="muted">({place.ratingCount.toLocaleString()})</span>
          <span className="dot">·</span>
          <span>{place.distanceKm}km</span>
          <span className="dot">·</span>
          <span>약 {place.stayMinutes}분 체류</span>
        </p>
        <p className="addr">{place.address}</p>
        {place.sourceUrl && (
          <a href={place.sourceUrl} target="_blank" rel="noreferrer" onClick={(e) => e.stopPropagation()}>
            홈페이지 ↗
          </a>
        )}
      </div>
    </li>
  )
})

export default PlaceCard
