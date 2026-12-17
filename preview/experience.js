;(() => {
  const header = document.querySelector('header')
  const shade = () => header.classList.toggle('shaded', window.scrollY > 24)
  shade()
  window.addEventListener('scroll', shade, {passive:true})

  // Each demonstration plays just once, when its section is visible.
  const motion = matchMedia('(prefers-reduced-motion: no-preference)')
  const start = section => section.classList.add('show-demo')
  const observer = 'IntersectionObserver' in window && new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        start(entry.target)
        observer.unobserve(entry.target)
      }
    }
  }, {threshold:0.18})
  document.querySelectorAll('[data-once]').forEach(section => {
    if (observer) observer.observe(section)
    else start(section)
    const replay = section.querySelector('[data-replay]')
    if (!replay) return
    replay.hidden = !motion.matches
    motion.addEventListener('change', () => { replay.hidden = !motion.matches })
    replay.addEventListener('click', () => {
      section.classList.remove('show-demo')
      void section.offsetWidth
      start(section)
    })
  })

  const intercom = document.querySelector('.intercom')
  if (intercom) {
    const action = intercom.querySelector('[data-answer]')
    const end = intercom.querySelector('[data-end]')
    const steps = {
      ringing: ['Incoming video call', 'Answer', 'connected'],
      connected: ['Call connected', 'Unlock door', 'unlocked'],
      unlocked: ['Door unlocked', 'End call', 'ended'],
      ended: ['Call ended', 'Replay demo', 'ringing']
    }
    function change(state) {
      intercom.dataset.state = state
      intercom.querySelector('[role="status"]').textContent = steps[state][0]
      action.querySelector('span').textContent = steps[state][1]
      end.hidden = state === 'ended' || state === 'unlocked'
      end.setAttribute('aria-label', state === 'ringing' ? 'Decline call' : 'End call')
    }
    end.addEventListener('click', () => {
      change('ended')
      action.focus({preventScroll:true})
    })
    action.addEventListener('click', () => change(steps[intercom.dataset.state][2]))
  }

  const home = document.querySelector('.residence')
  if (home) {
    const modes = home.querySelectorAll('button[data-mode]')
    for (const option of modes) {
      option.addEventListener('click', () => {
        const mode = option.dataset.mode
        home.dataset.mode = mode
        for (const b of modes) b.setAttribute('aria-pressed', String(b === option))
        for (const state of home.querySelectorAll('[data-home]')) state.textContent = state.dataset[mode]
      })
    }
    // site.js handles the selected button and the accessible output.
    const lobby = document.querySelector('.light-demo')
    lobby.querySelectorAll('.switch button').forEach((button, index) => {
      button.addEventListener('click', () => { lobby.dataset.light = index })
    })
  }
})()
