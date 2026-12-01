export interface Invoice {
  id: number;
  customer_email: string;
  amount_cents: number;
  notes: string | null;
}

const headers = { Authorization: "Bearer demo-token" };

export async function fetchInvoices(): Promise<Invoice[]> {
  const response = await fetch("/api/invoices", { headers });

  return response.json();
}
