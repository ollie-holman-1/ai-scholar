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
                        <div className="clarification-icon"></div>
                        <span>AI explanation</span>
                    </div>

                    <div className="clarification-body">
                        <Markdown remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]}>
                            {clarification}
                        </Markdown>
                    </div>
                </div>
            ) : (
                <div className="no-clarification">
                    <div className="no-clarification-header">
                        <div className="no-clarification-icon"></div>
                        <span>No clarification yet</span>
                    </div>

                    <span className="no-clarification-text">
                        Highlight text in your document and click Clarify to receive an AI-generated explanation.
                    </span>
                </div>
            )}
            
        </div>
    )
}