import './App.css'

function App() {
  return (
    <div id="gallery">
      <h1>SVG Animations</h1>

      {/* 1. Spinning Loader */}
      <div className="card">
        <h2>Spinning Loader</h2>
        <svg width="100" height="100" viewBox="0 0 100 100">
          <circle cx="50" cy="50" r="40" fill="none" stroke="#c084fc" strokeWidth="6">
            <animateTransform
              attributeName="transform"
              type="rotate"
              from="0 50 50"
              to="360 50 50"
              dur="1s"
              repeatCount="indefinite"
            />
          </circle>
          <circle cx="50" cy="50" r="40" fill="none" stroke="#e5e4e7" strokeWidth="6"
            strokeDasharray="30 220" strokeLinecap="round">
            <animateTransform
              attributeName="transform"
              type="rotate"
              from="0 50 50"
              to="360 50 50"
              dur="1.5s"
              repeatCount="indefinite"
            />
          </circle>
        </svg>
      </div>

      {/* 2. Pulsing Heart */}
      <div className="card">
        <h2>Pulsing Heart</h2>
        <svg width="100" height="100" viewBox="0 0 100 100">
          <g fill="#ef4444">
            <animateTransform
              attributeName="transform"
              type="scale"
              values="1;1.2;1"
              dur="0.8s"
              repeatCount="indefinite"
            />
            <path d="M50 88 C20 60 0 45 0 25 Q0 5 20 5 Q35 5 50 20 Q65 5 80 5 Q100 5 100 25 C100 45 80 60 50 88Z" />
          </g>
        </svg>
      </div>

      {/* 3. Morphing Shape */}
      <div className="card">
        <h2>Morphing Shape</h2>
        <svg width="100" height="100" viewBox="0 0 100 100">
          <polygon fill="#38bdf8">
            <animate
              attributeName="points"
              values="
                50 5,95 35,80 90,20 90,5 35;
                50 50,95 5,50 50,5 5,50 50;
                50 5,95 35,80 90,20 90,5 35
              "
              dur="3s"
              repeatCount="indefinite"
            />
          </polygon>
        </svg>
      </div>

      {/* 4. Bouncing Ball */}
      <div className="card">
        <h2>Bouncing Ball</h2>
        <svg width="100" height="150" viewBox="0 0 100 150">
          <rect x="10" y="140" width="80" height="4" rx="2" fill="#6b6375" />
          <circle cx="50" cy="20" r="14" fill="#fbbf24">
            <animate
              attributeName="cy"
              values="20;120;20"
              dur="1s"
              repeatCount="indefinite"
              calcMode="spline"
              keySplines="0.4 0 1 1;0 0 0.6 1"
            />
          </circle>
        </svg>
      </div>

      {/* 5. Progress Ring */}
      <div className="card">
        <h2>Progress Ring</h2>
        <svg width="100" height="100" viewBox="0 0 100 100">
          <circle cx="50" cy="50" r="42" fill="none" stroke="#e5e4e7" strokeWidth="6" />
          <circle cx="50" cy="50" r="42" fill="none" stroke="#22c55e" strokeWidth="6"
            strokeLinecap="round" strokeDasharray="264"
            transform="rotate(-90 50 50)">
            <animate
              attributeName="stroke-dashoffset"
              values="264;0;264"
              dur="3s"
              repeatCount="indefinite"
            />
          </circle>
          <text x="50" y="55" textAnchor="middle" fill="var(--text-h)" fontSize="16" fontWeight="bold">
            <animate
              attributeName="opacity"
              values="0;1;1;0"
              dur="3s"
              repeatCount="indefinite"
              keyTimes="0;0.3;0.7;1"
            />
            <tspan>Loading</tspan>
          </text>
        </svg>
      </div>

      {/* 6. Animated Gradient */}
      <div className="card">
        <h2>Animated Gradient</h2>
        <svg width="100" height="100" viewBox="0 0 100 100">
          <defs>
            <linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor="#c084fc">
                <animate attributeName="stopColor" values="#c084fc;#38bdf8;#c084fc" dur="3s" repeatCount="indefinite" />
              </stop>
              <stop offset="100%" stopColor="#f472b6">
                <animate attributeName="stopColor" values="#f472b6;#fbbf24;#f472b6" dur="3s" repeatCount="indefinite" />
              </stop>
            </linearGradient>
          </defs>
          <rect x="10" y="10" width="80" height="80" rx="16" fill="url(#grad)">
            <animate attributeName="rx" values="16;30;16" dur="2s" repeatCount="indefinite" />
          </rect>
        </svg>
      </div>

      {/* 7. Writing Text */}
      <div className="card">
        <h2>Writing Text</h2>
        <svg width="200" height="80" viewBox="0 0 200 80">
          <text x="10" y="50" fill="var(--text-h)" fontSize="28" fontWeight="bold" fontFamily="monospace">
            SVG
          </text>
          <text x="10" y="50" fill="#c084fc" fontSize="28" fontWeight="bold" fontFamily="monospace">
            <animate attributeName="clip-path" values="inset(0 100% 0 0);inset(0 0 0 0)" dur="2s" repeatCount="indefinite" />
            <animate attributeName="opacity" values="0;1" dur="0.5s" fill="freeze" />
            <tspan fill="#38bdf8">&lt;</tspan>SVG<tspan fill="#38bdf8">/&gt;</tspan>
          </text>
        </svg>
      </div>
    </div>
  )
}

export default App
