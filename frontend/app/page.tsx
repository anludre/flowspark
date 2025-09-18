import Button from '../components/Button'

export default function HomePage() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-6 p-8">
      <h1 className="text-3xl font-semibold">Hello, World</h1>
      <Button>Click me</Button>
    </main>
  )
}
