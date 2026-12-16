const menu = document.querySelector('.burger')
const more = document.querySelector('.dropdown button')
const toggle = (button, value) => button.setAttribute('aria-expanded', String(value))
for (const trigger of [menu, more]) {
  trigger.addEventListener('click', () => toggle(trigger, trigger.getAttribute('aria-expanded') !== 'true'))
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
const modal = document.querySelector('dialog')
const video = modal.querySelector('video')
document.querySelector('.play')?.addEventListener('click', () => {
  modal.showModal()
  video.play().catch(() => { /* Native controls are available for manual play. */ })
})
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
if (scene && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const pan = () => {
    if (window.scrollY <= innerHeight) scene.style.transform = 'translateY(' + window.scrollY * 0.2 + 'px)'
  }
  window.addEventListener('scroll', pan, { passive: true })
  pan()
}
