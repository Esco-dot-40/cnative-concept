import { Link, useLocation } from 'react-router-dom'
import styles from './Navigation.module.css'

interface NavigationProps {
  transparent?: boolean
}

const NAV_LINKS = [
  { path: '/',          label: 'Home'      },
  { path: '/about',     label: 'About'     },
  { path: '/wins',      label: 'Big Wins'  },
  { path: '/watch',     label: 'VODs'      },
  { path: '/socials',   label: 'Socials'   },
]

export default function Navigation({ transparent = false }: NavigationProps) {
  const { pathname } = useLocation()

  return (
    <nav className={`${styles.nav} ${transparent ? styles.transparent : ''}`}>
      <div className={styles.inner}>
        {/* Brand — the banner contains the wordmark; use it as the logo */}
        <Link to="/" className={styles.brand} aria-label="ClassicNative — home">
          <img
            src="/assets/brand/banner.png"
            alt="ClassicNative"
            className={styles.brandImg}
          />
        </Link>

        <ul className={styles.links} role="list">
          {NAV_LINKS.map(({ path, label }) => {
            const active = pathname === path
            return (
              <li key={path}>
                <Link
                  to={path}
                  className={`${styles.link} ${active ? styles.active : ''}`}
                  aria-current={active ? 'page' : undefined}
                >
                  {label}
                </Link>
              </li>
            )
          })}
        </ul>
      </div>
    </nav>
  )
}
