import { FC } from 'react';

interface Props {
  value: string;
  onChange: (value: string) => void;
  onSubmit: () => void;
  loading?: boolean;
}

const PromptInput: FC<Props> = ({ value, onChange, onSubmit, loading }) => {
  return (
    <div className="space-y-2">
      <textarea
        value={value}
        onChange={(e) => onChange(e.target.value)}
        rows={4}
        className="w-full p-2 border rounded"
        placeholder="Describe the policy (e.g., disable USB access)"
      ></textarea>
      <button
        onClick={onSubmit}
        className="px-4 py-2 bg-green-600 text-white rounded"
        disabled={loading}
      >
        {loading ? 'Generating...' : 'Generate GPO'}
      </button>
    </div>
  );
};

export default PromptInput;