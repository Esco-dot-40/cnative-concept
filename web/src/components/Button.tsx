import { ReactNode, ButtonHTMLAttributes } from 'react'
import '../styles/buttons.css'

interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  children: ReactNode
  variant?: 'primary' | 'secondary' | 'ghost'
  size?: 'small' | 'medium' | 'large'
}

export default function Button({
  children,
  variant = 'primary',
  size = 'medium',
  className = '',
  ...props
}: ButtonProps) {
  const variantClass = variant === 'primary' ? 'btnPrimary' :
                       variant === 'secondary' ? 'btnSecondary' : 'btnGhost'
  const sizeClass = size === 'small' ? 'btnSmall' : 
                    size === 'large' ? 'btnLarge' : ''
  
  return (
    <button 
      className={`btn ${variantClass} ${sizeClass} ${className}`.trim()}
      {...props}
    >
      {children}
    </button>
  )
}
