import { useMutation, useQueryClient } from "@tanstack/react-query";
import { refundInvoice } from "../api";

export function RefundButton({ invoiceId }: { invoiceId: number }) {
  const queryClient = useQueryClient();
  const refund = useMutation({
    mutationFn: () => refundInvoice(invoiceId),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ["invoices"] }),
  });

  return <button onClick={() => refund.mutate()}>Refund</button>;
}
