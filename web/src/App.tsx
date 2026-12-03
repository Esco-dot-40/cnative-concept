import { Routes, Route } from 'react-router-dom'
import Home from './pages/Home'
import About from './pages/About'
import Wins from './pages/Wins'
import Watch from './pages/Watch'
import Socials from './pages/Socials'
import Community from './pages/Community'
import NotFound from './pages/NotFound'

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/about" element={<About />} />
      <Route path="/wins" element={<Wins />} />
      <Route path="/wins/:slug" element={<Wins />} />
      <Route path="/watch" element={<Watch />} />
      <Route path="/watch/:id" element={<Watch />} />
      <Route path="/socials" element={<Socials />} />
      <Route path="/community" element={<Community />} />
      <Route path="*" element={<NotFound />} />
    </Routes>
  )
}
