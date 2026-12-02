import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// 개발 중 /api 요청은 로컬 백엔드(8000)로 넘긴다. 배포 시엔 백엔드가 이 빌드 결과를 직접 서빙
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: { '/api': 'http://localhost:8000' },
  },
})
