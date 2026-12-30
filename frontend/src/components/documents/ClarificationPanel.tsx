import { Sparkles } from 'lucide-react';

import '../../styles/components/documents/ClarificationPanel.css';

// Important markdown and latex libraries
import Markdown from 'react-markdown';
import rehypeKatex from 'rehype-katex'
import remarkMath from 'remark-math';
import 'katex/dist/katex.min.css';

export default function ClarificationPanel({clarification} : {clarification: string}) {

    return (
        <div className="clarification-panel">
            {clarification != '' ? (
                <div className="clarification-result">
                    <div className="clarification-header">
                        <div className="clarification-icon">
                            
                        </div>
                        <span>AI explanation</span>
                    </div>

                    <div className="clarification-body">
                        <Markdown remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]}>
                            {clarification}
                        </Markdown>
                    </div>
                </div>
            ) : (
                <div className="empty-state">
                    <div className="empty-state-header">
                        <div className="empty-state-icon">
                            <Sparkles size={20} strokeWidth={1.75} />
                        </div>
                        <span>No clarification yet</span>
                    </div>

                    <span className="empty-state-text">
                        Highlight text in your document and click Clarify to receive an AI-generated explanation.
                    </span>
                </div>
            )}
            
        </div>
    )
}