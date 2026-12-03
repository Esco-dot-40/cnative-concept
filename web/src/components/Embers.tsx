import { useEffect, useRef } from 'react'
import styles from './Embers.module.css'

interface Particle {
  x: number
  y: number
  vx: number
  vy: number
  size: number
  alpha: number
  alphaDir: number
  color: string
}

const COLORS = ['#F15A0A', '#FF8A12', '#FFC928', '#F15A0A']

function mkParticle(W: number, H: number): Particle {
  return {
    x: Math.random() * W,
    y: H + Math.random() * 100,
    vx: (Math.random() - 0.5) * 0.4,
    vy: -(Math.random() * 0.6 + 0.15),
    size: Math.random() * 2.5 + 0.5,
    alpha: Math.random() * 0.4 + 0.05,
    alphaDir: Math.random() > 0.5 ? 1 : -1,
    color: COLORS[Math.floor(Math.random() * COLORS.length)],
  }
}

export default function Embers() {
  const canvasRef = useRef<HTMLCanvasElement>(null)

  useEffect(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return

    const canvas = canvasRef.current
    if (!canvas) return
    const ctx = canvas.getContext('2d')
    if (!ctx) return

    let W = window.innerWidth
    let H = window.innerHeight
    const isMobile = W < 768
    const COUNT = isMobile ? 25 : 60

    canvas.width = W
    canvas.height = H

    const particles: Particle[] = Array.from({ length: COUNT }, () => {
      const p = mkParticle(W, H)
      p.y = Math.random() * H  // scatter on first load
      return p
    })

    let raf: number

    const tick = () => {
      ctx.clearRect(0, 0, W, H)

      for (const p of particles) {
        p.x += p.vx
        p.y += p.vy
        p.alpha += p.alphaDir * 0.003
        if (p.alpha > 0.55 || p.alpha < 0.03) p.alphaDir *= -1

        // gentle horizontal drift
        p.vx += (Math.random() - 0.5) * 0.02
        p.vx = Math.max(-0.5, Math.min(0.5, p.vx))

        if (p.y < -20) Object.assign(p, mkParticle(W, H))

        ctx.save()
        ctx.globalAlpha = p.alpha
        ctx.fillStyle = p.color
        ctx.beginPath()
        ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2)
        ctx.fill()
        ctx.restore()
      }

      raf = requestAnimationFrame(tick)
    }

    tick()

    const onResize = () => {
      W = window.innerWidth
      H = window.innerHeight
      canvas.width = W
      canvas.height = H
    }
    window.addEventListener('resize', onResize)

    const onVis = () => {
      if (document.hidden) cancelAnimationFrame(raf)
      else tick()
    }
    document.addEventListener('visibilitychange', onVis)

    return () => {
      cancelAnimationFrame(raf)
      window.removeEventListener('resize', onResize)
      document.removeEventListener('visibilitychange', onVis)
    }
  }, [])

  return <canvas ref={canvasRef} className={styles.canvas} aria-hidden="true" />
}
