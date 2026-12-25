import { execFileSync } from 'node:child_process'
import { existsSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const webDir = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const rootVenv = resolve(webDir, '..', '.venv')

if (existsSync(rootVenv) && !process.env.CF_PAGES) {
  execFileSync('uv', ['run', '--no-sync', 'python', 'scripts/build_data.py'], {
    cwd: webDir,
    stdio: 'inherit',
  })
} else {
  execFileSync('bash', ['scripts/build-cloudflare.sh', '--data-only'], {
    cwd: webDir,
    stdio: 'inherit',
  })
}
