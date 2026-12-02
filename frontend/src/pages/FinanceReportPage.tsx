import { useQuery } from "@tanstack/react-query";
import { exportInvoices } from "../api";

export function FinanceReportPage() {
  const { data = [] } = useQuery({ queryKey: ["invoices", "export"], queryFn: exportInvoices });
  const total = data.reduce((sum, invoice) => sum + invoice.amount_cents, 0);

  return <p>Total billed: {total / 100}</p>;
}
