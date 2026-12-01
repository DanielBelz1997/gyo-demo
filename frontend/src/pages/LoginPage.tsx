export function LoginPage() {
  return <button onClick={() => localStorage.setItem("token", "demo-token")}>Sign in</button>;
}
