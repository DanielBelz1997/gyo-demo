import { useQuery } from "@tanstack/react-query";
import { fetchInvoices } from "../api";

export function InvoicesPage() {
  const { data = [] } = useQuery({ queryKey: ["invoices"], queryFn: fetchInvoices });

  return (
    <table>
      <tbody>
        {data.map((invoice) => (
          <tr key={invoice.id}>
            <td>{invoice.customer_email}</td>
            <td>{invoice.amount_cents / 100}</td>
            <td>{invoice.notes}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
