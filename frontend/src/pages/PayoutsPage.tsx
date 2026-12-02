import { useQuery } from "@tanstack/react-query";
import { fetchPayouts } from "../payoutsApi";

export function PayoutsPage() {
  const { data = [] } = useQuery({ queryKey: ["payouts"], queryFn: fetchPayouts });

  return (
    <table>
      <tbody>
        {data.map((payout) => (
          <tr key={payout.id}>
            <td>{payout.partner_id}</td>
            <td>{payout.amount_cents / 100}</td>
            <td>{payout.transfer_id}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
