;(() => {
  const directory = document.querySelector('.directory')
  const views = directory.querySelector('.team-views')
  const people = [...directory.querySelectorAll('.person')]
  const dialog = document.querySelector('.profile')
  const copy = dialog.querySelector('.profile-info')
  const counter = dialog.querySelector('.profile-controls span')
  let index = 0

  for (const button of views.querySelectorAll('button')) {
    button.addEventListener('click', () => {
      directory.dataset.layout = button.dataset.view
      for (const item of views.children) item.setAttribute('aria-pressed', String(item === button))
    })
  }
  views.hidden = false

  // Keep the native disclosures usable without dialog support or JavaScript.
  if (!dialog.showModal) return
  function show(position) {
    index = (position + people.length) % people.length
    const person = people[index]
    const image = person.querySelector('img').cloneNode()
    image.loading = 'eager'
    dialog.querySelector('.profile-photo').replaceChildren(image)
    copy.querySelector('h2').textContent = person.querySelector('.person-name').textContent
    copy.querySelector('.profile-role').textContent = person.querySelector('.person-role').textContent
    const biography = person.querySelector('.biography').cloneNode(true)
    const links = biography.querySelector('.profile-links')
    dialog.querySelector('.profile-full').replaceChildren(links.querySelector('.full-biography'))
    if (!links.childElementCount) links.remove()
    copy.querySelector('.biography').replaceWith(biography)
    counter.textContent = (index + 1) + ' / ' + people.length
    if (!dialog.open) dialog.showModal()
    copy.scrollTop = 0
  }
  people.forEach((person, i) => {
    const trigger = person.querySelector('summary')
    trigger.setAttribute('aria-haspopup', 'dialog')
    trigger.addEventListener('click', event => {
      event.preventDefault()
      show(i)
    })
  })
  dialog.querySelector('.profile-close').addEventListener('click', () => dialog.close())
  dialog.addEventListener('click', event => {
    if (event.target === dialog) dialog.close()
  })
  for (const button of dialog.querySelectorAll('[data-move]')) {
    button.addEventListener('click', () => show(index + Number(button.dataset.move)))
  }
  dialog.addEventListener('keydown', event => {
    if (event.altKey || event.metaKey || event.ctrlKey) return
    if (event.key === 'ArrowLeft') show(index - 1)
    if (event.key === 'ArrowRight') show(index + 1)
  })
  window.addEventListener('hashchange', () => {
    if (dialog.open) dialog.close()
  })
})()
