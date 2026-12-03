import { Link } from 'react-router-dom'
import Layout from '@/components/Layout'
import styles from './NotFound.module.css'

export default function NotFound() {
  return (
    <Layout>
      <div className={styles.notFound}>
        <h1 className={styles.code}>404</h1>
        <h2 className={styles.title}>Page Not Found</h2>
        <p className={styles.description}>
          The page you're looking for doesn't exist.
        </p>
        <Link to="/" className={styles.link}>
          Go Home
        </Link>
      </div>
    </Layout>
  )
}
