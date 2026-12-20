// No dependencies. Supply the same promises to each implementation.
export async function check(version, olderLast) {
  let visible = '', latest = 0, pending = []
  function search(query) {
    const id = ++latest
    const result = new Promise(resolve => pending.push(() => resolve(query)))
    return result.then(value => {
      if (version === 'proposed' || id === latest) visible = value
    })
  }
  const done = [search('cam'), search('camera')]
  if (olderLast) pending.reverse()
  for (const resolve of pending) resolve()
  await Promise.all(done)
  return visible
}
