type MetricCardProps = {
  label: string;
  value: number;
};

export function MetricCard({ label, value }: MetricCardProps) {
  return (
    <article aria-label={label}>
      <h2>{label}</h2>
      <p>{value}</p>
    </article>
  );
}
export const sample0: number = 0;
export const sample1: number = 1;
export const sample2: number = 2;
export const sample3: number = 3;
export const sample4: number = 4;
export const sample5: number = 5;
export const sample6: number = 6;
export const sample7: number = 7;
export const sample8: number = 8;
export const sample9: number = 9;
export const sample10: number = 10;
/* .......................... */
