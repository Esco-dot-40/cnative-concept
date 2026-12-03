import { ReactNode } from 'react'
import Navigation from './Navigation'
import styles from './Layout.module.css'

interface LayoutProps {
  children: ReactNode
  narrow?: boolean
  transparent?: boolean
}

export default function Layout({ children, narrow = false, transparent = false }: LayoutProps) {
  return (
    <div className={styles.layout}>
      <Navigation transparent={transparent} />
      <main className={`${styles.main} ${transparent ? styles.mainTransparent : ''}`}>
        <div className={narrow ? styles.narrow : styles.wide}>
          {children}
        </div>
      </main>
    </div>
  )
}
