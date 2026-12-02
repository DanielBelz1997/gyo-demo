import { useQuery } from "@tanstack/react-query";
import { fetchTeams } from "../teamsApi";
import { TeamList } from "../components/TeamList";

export function TeamsPage() {
  const { data = [] } = useQuery({ queryKey: ["teams"], queryFn: fetchTeams });

  return <TeamList teams={data} />;
}
