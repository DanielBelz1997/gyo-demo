import type { ReactNode } from "react";
import { Navigate } from "react-router-dom";

export function RequireLogin({ children }: { children: ReactNode }) {
  const signedIn = localStorage.getItem("token") !== null;

  return signedIn ? <>{children}</> : <Navigate to="/login" replace />;
}
