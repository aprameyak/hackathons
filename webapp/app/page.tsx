import { getAllListingsData } from '@/lib/listings';
import HackathonsClient from '@/components/HackathonsClient';


export default function Home() {
  const data = getAllListingsData();
  return <HackathonsClient data={data} />;
}
