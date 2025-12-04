import React, { useState } from 'react'

return default function Stories(){
  const [showStoryPreview, setShowStoryPreview] = useState(null)
 
  return(
    <>
    <div className="border-b">
      <div className='flex overflow-x-auto p-4 gap-4 no-scrollbar'>
        {stories}
      </div>
    </div>
    
    </>
  )
}