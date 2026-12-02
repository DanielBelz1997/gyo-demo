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

export async function refundInvoice(invoiceId: number): Promise<Invoice> {
  const response = await fetch(`/api/invoices/${invoiceId}/refund`, { method: "POST", headers });

  return response.json();
}

export async function exportInvoices(): Promise<Invoice[]> {
  const response = await fetch("/api/invoices/export");

  return response.json();
}
