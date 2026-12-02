export interface Payout {
  id: number;
  partner_id: number;
  amount_cents: number;
  transfer_id: string;
}

const headers = { Authorization: "Bearer demo-token" };

export async function fetchPayouts(): Promise<Payout[]> {
  const response = await fetch("/api/payouts", { headers });

  return response.json();
}
