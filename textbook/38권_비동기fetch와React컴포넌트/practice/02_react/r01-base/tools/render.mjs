// 38권 · 컴포넌트를 HTML 글자로 그려 보기 (브라우저 없이, Vite + react-dom/server)
// 사용: node tools/render.mjs src/examples/Ex20Props.jsx      (r01-base 폴더에서)
import { copyFileSync, rmSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { createElement } from 'react'
import { renderToStaticMarkup } from 'react-dom/server'
import { createServer } from 'vite'

export async function loadComponent(file, server) {
  // 프로젝트 밖의 파일(해답 등)은 src 안으로 잠깐 복사해서 불러온다 (react를 찾을 수 있게)
  const root = process.cwd()
  const full = path.resolve(file)
  let rel = path.relative(root, full)
  let temp = null
  if (rel.startsWith('..')) {
    temp = path.join(root, 'src', '__check_tmp.jsx')
    copyFileSync(full, temp)
    rel = path.relative(root, temp)
  }
  try {
    return await server.ssrLoadModule('/' + rel.split(path.sep).join('/'))
  } finally {
    if (temp) rmSync(temp, { force: true })
  }
}

export async function withServer(fn) {
  const server = await createServer({ server: { middlewareMode: true }, appType: 'custom', logLevel: 'error' })
  try {
    return await fn(server)
  } finally {
    await server.close()
  }
}

export const html = (Comp, props = {}) => renderToStaticMarkup(createElement(Comp, props))

if (fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) { // 이 파일을 직접 실행했을 때만
  await withServer(async (server) => {
    const mod = await loadComponent(process.argv[2], server)
    // 태그마다 줄을 바꿔 읽기 쉽게
    console.log(html(mod.default).replace(/></g, '>\n<'))
  })
}
