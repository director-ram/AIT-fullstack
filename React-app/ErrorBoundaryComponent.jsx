export const ErrorBoundaryComponent = ({error}) => {
    return (
        <div className="error-boundary">
            <h1>Error Boundary</h1>
            <p>Something went wrong</p>
            <p>Please try again later</p>
            <p>If the problem persists, please contact support</p>
            <p>Error: {error.message}</p>
        </div>
    )
}