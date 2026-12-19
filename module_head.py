# -*- coding: utf-8 -*-

HTML_HEAD = """<!DOCTYPE html>
<html lang="id" class="light">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>GrantTrace • Sistem Audit Trail Beasiswa Kampus Berbasis Solana Blockchain</title>
  
  <!-- Google Fonts: Plus Jakarta Sans, Fraunces, JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,700;0,9..144,800;1,9..144,600&family=JetBrains+Mono:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            sans: ['"Plus Jakarta Sans"', 'system-ui', '-apple-system', 'sans-serif'],
            display: ['"Fraunces"', 'Georgia', 'serif'],
            mono: ['"JetBrains Mono"', 'monospace']
          },
          colors: {
            brand: {
              50: '#ecfdf5',
              100: '#d1fae5',
              200: '#a7f3d0',
              300: '#6ee7b7',
              400: '#34d399',
              500: '#10b981',
              600: '#059669',
              700: '#047857',
              800: '#065f46',
              900: '#064e3b',
              950: '#022c22'
            },
            solana: {
              purple: '#7C3AED',
              indigo: '#4F46E5',
              green: '#10B981',
              cyan: '#06B6D4',
              softPurple: '#F5F3FF',
              softGreen: '#ECFDF5',
              softBlue: '#EEF2FF'
            },
            gold: {
              50: '#fffbeb',
              100: '#fef3c7',
              200: '#fde68a',
              300: '#fcd34d',
              400: '#fbbf24',
              500: '#f59e0b',
              600: '#d97706',
              700: '#b45309'
            }
          }
        }
      }
    }
  </script>
  
  <!-- Lucide Icons -->
  <script src="https://unpkg.com/lucide@latest" defer></script>
  <!-- QRCode.js -->
  <script src="https://cdn.jsdelivr.net/npm/qrcodejs@1.0.0/qrcode.min.js" defer></script>
  <!-- Local @solana/web3.js IIFE Bundle -->
  <script src="/vendor/solana-web3.min.js" defer></script>

  <style>
    :root {
      --bg-page: #F8FAFC;
      --card-bg: #FFFFFF;
      --card-border: #E2E8F0;
      --brand-primary: #059669;
      --brand-accent: #10B981;
      --solana-indigo: #4F46E5;
      --solana-purple: #7C3AED;
      --gold-accent: #D97706;
    }

    html {
      scroll-behavior: auto;
    }

    body {
      background-color: var(--bg-page);
      color: #0F172A;
      font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
      overflow-x: hidden;
      -webkit-font-smoothing: antialiased;
      text-rendering: optimizeSpeed;
    }

    /* Fixed GPU-accelerated background canvas - 0 repaint during scroll */
    .bg-mesh-canvas {
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: -10;
      background-color: #F8FAFC;
      background-image: 
        radial-gradient(ellipse at 5% 5%, rgba(209, 250, 229, 0.55) 0%, transparent 45%),
        radial-gradient(ellipse at 95% 5%, rgba(238, 242, 255, 0.65) 0%, transparent 45%),
        radial-gradient(ellipse at 50% 50%, rgba(254, 243, 199, 0.25) 0%, transparent 45%),
        radial-gradient(ellipse at 95% 95%, rgba(209, 250, 229, 0.4) 0%, transparent 45%);
      transform: translateZ(0);
      contain: strict;
    }

    /* Card Styling - High performance hardware accelerated transitions */
    .card-light {
      background: #FFFFFF;
      border: 1px solid #E2E8F0;
      box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.05), 0 2px 6px -1px rgba(15, 23, 42, 0.02);
      transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.2s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .card-light:hover {
      transform: translateY(-2px);
      box-shadow: 0 12px 28px -4px rgba(16, 185, 129, 0.12), 0 4px 10px -2px rgba(15, 23, 42, 0.03);
      border-color: #A7F3D0;
    }

    .card-glass {
      background: rgba(255, 255, 255, 0.90);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border: 1px solid rgba(226, 232, 240, 0.85);
      box-shadow: 0 8px 30px rgba(0, 0, 0, 0.04);
    }

    /* Gradient Text */
    .gradient-solana {
      background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 45%, #059669 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    .gradient-emerald {
      background: linear-gradient(135deg, #047857 0%, #10B981 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    .gradient-gold {
      background: linear-gradient(135deg, #B45309 0%, #F59E0B 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    /* Animations */
    @keyframes floatSoft {
      0%, 100% { transform: translateY(0px) rotate(0deg); }
      50% { transform: translateY(-7px) rotate(1deg); }
    }
    @keyframes floatReverse {
      0%, 100% { transform: translateY(0px) rotate(0deg); }
      50% { transform: translateY(6px) rotate(-1.5deg); }
    }
    @keyframes pulseGlow {
      0%, 100% { opacity: 0.6; transform: scale(1); }
      50% { opacity: 1; transform: scale(1.04); }
    }
    @keyframes dashStream {
      to { stroke-dashoffset: -40; }
    }
    @keyframes coinShine {
      0%, 100% { filter: drop-shadow(0 4px 12px rgba(245, 158, 11, 0.3)); }
      50% { filter: drop-shadow(0 8px 24px rgba(245, 158, 11, 0.6)); }
    }

    .animate-float {
      animation: floatSoft 5s ease-in-out infinite;
    }
    .animate-float-reverse {
      animation: floatReverse 6s ease-in-out infinite;
    }
    .animate-pulse-glow {
      animation: pulseGlow 3s ease-in-out infinite;
    }
    .stream-laser {
      stroke-dasharray: 8 6;
      animation: dashStream 1.5s linear infinite;
    }
    .coin-glow {
      animation: coinShine 4s ease-in-out infinite;
    }

    /* Custom Scrollbar */
    ::-webkit-scrollbar {
      width: 7px;
      height: 7px;
    }
    ::-webkit-scrollbar-track {
      background: #F1F5F9;
    }
    ::-webkit-scrollbar-thumb {
      background: #CBD5E1;
      border-radius: 9999px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: #10B981;
    }

    /* Interactive button lift */
    .btn-lift {
      transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .btn-lift:hover {
      transform: translateY(-2px);
      box-shadow: 0 8px 20px -3px rgba(16, 185, 129, 0.25);
    }
    .btn-lift:active {
      transform: translateY(0px);
    }
  </style>
</head>
"""
