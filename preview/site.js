const menu = document.querySelector('.burger')
const more = document.querySelector('.dropdown button')
const toggle = (button, value) => button.setAttribute('aria-expanded', String(value))
for (const trigger of [menu, more]) {
  trigger.addEventListener('click', event => {
    const open = trigger.getAttribute('aria-expanded') !== 'true'
    toggle(trigger, open)
    if (trigger === menu && open && event.detail === 0) document.querySelector('#menu a').focus()
  })
  document.addEventListener('click', e => {
    if (!e.target.closest(trigger === menu ? 'header' : '.dropdown')) toggle(trigger, false)
  })
  document.addEventListener('focusin', e => {
    if (!e.target.closest(trigger === menu ? 'header' : '.dropdown')) toggle(trigger, false)
  })
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && trigger.getAttribute('aria-expanded') === 'true') {
      toggle(trigger, false)
      trigger.focus()
    }
  })
}
const modal = document.querySelector('.film')
const video = modal.querySelector('video')
document.querySelectorAll('.play').forEach(button => button.addEventListener('click', () => {
  modal.showModal()
  video.play().catch(() => { /* Native controls are available for manual play. */ })
}))
modal.addEventListener('click', e => {
  if (e.target !== video) modal.close()
})
modal.addEventListener('close', () => {
  video.pause()
  video.currentTime = 0
})
document.querySelectorAll('.switch button').forEach(button => {
  button.addEventListener('click', () => {
    for (const el of button.parentNode.children) el.setAttribute('aria-pressed', String(el === button))
    button.closest('aside').querySelector('output').textContent = button.dataset.result
  })
})
const scene = document.querySelector('.scene')
if (scene) {
  const header = document.querySelector('header')
  const hero = document.querySelector('.hero')
  const entrance = document.querySelector('.entrance')
  const device = scene.querySelector('.device')
  const journeys = document.querySelector('.journeys')
  const pause = journeys.querySelector('.motion')
  const motion = matchMedia('(prefers-reduced-motion: no-preference)')
  const clamp = n => Math.max(0, Math.min(1, n))
  // Coordinates follow the pool inside the 2:1 photograph, including mobile crops.
  const pool = journeys.querySelector('.gym i')
  for (let n = 0; n < 68; n++) {
    const glint = document.createElement('b')
    const x = 59 + (n * 17.31 % 40)
    glint.style.left = x + '%'
    glint.style.top = 45 + (x - 59) * .17 + (n * 7.13 % (3 + (x - 59) * .57)) + '%'
    glint.style.setProperty('--time', (1.7 + n % 7 * .28) + 's')
    glint.style.setProperty('--delay', -n * .37 + 's')
    pool.append(glint)
  }
  let inView = false
  function playback() {
    journeys.classList.toggle('still', !inView || document.hidden || journeys.classList.contains('paused'))
  }
  pause.hidden = false
  pause.addEventListener('click', () => {
    const paused = journeys.classList.toggle('paused')
    pause.setAttribute('aria-label', paused ? 'Play background motion' : 'Pause background motion')
    playback()
  })
  document.addEventListener('visibilitychange', playback)
  new IntersectionObserver(([entry]) => {
    inView = entry.isIntersecting
    playback()
  }).observe(journeys)
  const sequences = Array.from(document.querySelectorAll('.sequence'), section => {
    const frames = Array.from(section.querySelectorAll('.frame'))
    const buttons = Array.from(section.querySelectorAll('.steps button'))
    const stage = section.querySelector('.stage')
    buttons.forEach((button, i) => {
      button.addEventListener('click', () => {
        const rect = section.getBoundingClientRect()
        const offset = (rect.height - stage.offsetHeight) * i / (frames.length - 1)
        window.scrollTo({top: scrollY + rect.top + offset, behavior: 'smooth'})
      })
    })
    function show(index) {
      if (section.dataset.step === String(index)) return
      if (index < 0) delete section.dataset.step
      else section.dataset.step = index
      frames.forEach((frame, i) => {
        frame.inert = index >= 0 && i !== index
        frame.classList.toggle('active', i === index)
        buttons[i].setAttribute('aria-pressed', String(i === index))
      })
    }
    function layout() {
      const narrow = innerWidth <= 730
      let fits = motion.matches && innerHeight >= (narrow ? 675 : 600) && innerWidth >= 340
      section.classList.toggle('pinned', fits)
      if (fits) {
        const h = stage.offsetHeight
        const tour = section.classList.contains('tour')
        fits = frames.every(frame => {
          const note = frame.querySelector('.note').offsetHeight
          const title = frame.querySelector(':scope > h3')?.offsetHeight || 0
          if (narrow) return tour ? note < .25*h : note + title < .61*h
          return Math.max(note, title) < .61*h
        })
        section.classList.toggle('pinned', fits)
      }
      if (!fits) show(-1)
    }
    function draw() {
      if (!section.classList.contains('pinned')) return
      const rect = section.getBoundingClientRect()
      const height = stage.offsetHeight
      const progress = clamp(-rect.top / (rect.height - height))
      show(Math.round(progress * (frames.length - 1)))
      if (rect.bottom >= 0 && rect.top < innerHeight) {
        const travel = clamp((height - rect.top) / (rect.height + height))
        stage.style.setProperty('--zoom', (1.03 - travel * .03).toFixed(4))
      }
    }
    return {layout, draw}
  })
  let pending = false
  function paint() {
    pending = false
    header.classList.toggle('scrolled', scrollY > 32)
    if (!document.body.classList.contains('home')) return
    sequences.forEach(sequence => sequence.draw())
    if (!motion.matches) return
    const p = clamp(scrollY / hero.offsetHeight)
    device.classList.toggle('granted', p > .12)
    scene.style.transform = 'translateY(' + p * 22 + '%) scale(' + (1 + p * .24) + ')'
    const rect = entrance.getBoundingClientRect()
    const location = rect.top / innerHeight
    const inset = clamp((location - .38) / .62)
    const reveal = clamp((.4 - location) / .3)
    entrance.style.clipPath = 'inset(0 ' + inset * 23 + '% round ' + inset * 24 + 'vw)'
    entrance.style.setProperty('--reveal', reveal)
    entrance.style.setProperty('--rise', (1 - reveal) * 36 + 'px')
  }
  function schedule() {
    if (!pending) requestAnimationFrame(paint)
    pending = true
  }
  function resize() {
    sequences.forEach(sequence => sequence.layout())
    scene.style.transform = ''
    device.classList.remove('granted')
    entrance.style.clipPath = ''
    entrance.style.removeProperty('--reveal')
    entrance.style.removeProperty('--rise')
    paint()
  }
  window.addEventListener('scroll', schedule, {passive: true})
  window.addEventListener('resize', resize)
  window.addEventListener('pageshow', resize)
  window.addEventListener('hashchange', schedule)
  motion.addEventListener('change', resize)
  document.fonts.ready.then(resize)
  resize()
}
