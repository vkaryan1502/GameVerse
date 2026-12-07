import React from 'react';
import {Link} from 'react-router-dom';
import Icon from './Icon';
export default function SectionHeading({eyebrow,title,description,to,link='View all games'}){return <div className="section-heading"><div>{eyebrow&&<span className="eyebrow">{eyebrow}</span>}<h2>{title}</h2>{description&&<p>{description}</p>}</div>{to&&<Link className="text-link" to={to}>{link}<Icon name="arrow" size={17}/></Link>}</div>}
