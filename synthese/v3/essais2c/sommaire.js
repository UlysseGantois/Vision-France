const guide = document.querySelector('.guide')
const bouton = guide.querySelector('button')
const liens = [...guide.querySelectorAll('a')]
const sections = liens.map(lien => document.querySelector(lien.hash))
const mobile = matchMedia('(max-width:60rem)')
function fermer() {
  bouton.setAttribute('aria-expanded', 'false')
}
function suivre() {
  const bas = window.innerHeight + scrollY >= document.documentElement.scrollHeight - 2
  const limite = Math.max(100, innerHeight * 0.22)
  const index = bas ? sections.length - 1 :
    Math.max(0, sections.findLastIndex(section => section.getBoundingClientRect().top <= limite))
  if (liens[index].hasAttribute('aria-current')) return
  liens.forEach(lien => lien.removeAttribute('aria-current'))
  liens[index].setAttribute('aria-current', 'location')
  bouton.querySelector('span').textContent = ' · ' + liens[index].textContent
}
function adapter() {
  bouton.hidden = !mobile.matches
  fermer()
  suivre()
}
bouton.addEventListener('click', () => {
  bouton.setAttribute('aria-expanded', String(bouton.getAttribute('aria-expanded') !== 'true'))
})
guide.addEventListener('keydown', event => {
  if (event.key === 'Escape' && !bouton.hidden) {
    fermer()
    bouton.focus()
  }
})
document.addEventListener('click', event => {
  if (!bouton.contains(event.target)) fermer()
})
mobile.addEventListener('change', adapter)
window.addEventListener('scroll', suivre, {passive:true})
window.addEventListener('resize', suivre)
document.addEventListener('toggle', suivre, true)
adapter()
