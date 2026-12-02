import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { BrowserRouter, Route, Routes } from "react-router-dom";
import { RequireLogin } from "./components/RequireLogin";
import { InvoicesPage } from "./pages/InvoicesPage";
import { LoginPage } from "./pages/LoginPage";
import { TeamsPage } from "./pages/TeamsPage";

const queryClient = new QueryClient();

export function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <Routes>
          <Route path="/login" element={<LoginPage />} />
          <Route path="/invoices" element={<RequireLogin><InvoicesPage /></RequireLogin>} />
          <Route path="/teams" element={<RequireLogin><TeamsPage /></RequireLogin>} />
        </Routes>
      </BrowserRouter>
    </QueryClientProvider>
  );
}
